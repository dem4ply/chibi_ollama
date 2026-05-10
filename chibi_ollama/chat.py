import logging
from chibi_atlas import Chibi_atlas


logger = logging.getLogger( "chibi_ollama.chat" )


class Chat:
    def __init__( self, model ):
        self.model = model
        self.history = []
        self._history_responses = []
        self._tools = []

    def build_write_messages( self ):
        data = Chibi_atlas()
        data.model = self.model.name
        data.think = self.model.think
        data.stream = False
        data.messages = self.messages

        if self.tools:
            data.tools = [ t.to_dict() for t in self.tools ]
        if self.model.options:
            data.options = self.model.options
        return data

    def build_write_input( self, message, role ):
        data = self.build_write_messages()
        new_message = Chat_history()
        new_message.message = Chibi_atlas()
        new_message.message.role = role
        new_message.message.content = message
        new_message.chat = self
        self._history_responses.append( None )
        self.history.append( new_message )
        data.messages.append( new_message.message )

        return data

    def write( self, message, role="user" ):
        """
        data = Chibi_atlas()
        data.model = self.model.name
        data.think = self.model.think
        data.stream = False
        data.messages = self.messages
        data.messages.append( {
            "role": role,
            "content": message,
        } )
        if self.tools:
            data.tools = [ t.to_dict() for t in self.tools ]
        """

        data = self.build_write_input( message, role )

        response = self.model.api.chat.post( json=data )
        response.context.chat = self
        self._history_responses.append( response )
        result = response.native
        self.history.append( result )
        return [ result ] + self.answer_tools_calls()

    @property
    def messages( self ):
        messages = []
        for history in self.history:
            messages.append( history.message )
            if history.tool_calls:
                for tool_call in history.tool_calls:
                    if "answer" not in tool_call or tool_call.answer is None:
                        raise NotImplementedError( "tool call sin responder" )
                    messages.append( Chibi_atlas( {
                        "role": "tool",
                        "content": tool_call.answer,
                        "tool_name": tool_call.function.name,
                        "tool_id": tool_call.id,
                    } ) )

        return messages
        messages = [ h.message for h in self.history ]
        return messages

    @property
    def tools( self ):
        return self._tools

    @property
    def tools_by_name( self ):
        return Chibi_atlas( {
            tool.name: tool for tool in self.tools
        } )

    def answer_tools_calls( self ):
        history_with_missing_tools_answers = filter(
            lambda x: x.has_unanswer_tool, self.history )
        need_respose_chat = False
        for history in history_with_missing_tools_answers:
            history.answer_tools( self )
            need_respose_chat = True

        if need_respose_chat:
            data = self.build_write_messages()
            response = self.model.api.chat.post( json=data )
            response.context.chat = self
            self._history_responses.append( response )
            self.history.append( response.native )
            return [ response.native ]
        return []


class Chat_history( Chibi_atlas ):
    @property
    def has_unanswer_tool( self ):
        if "tool_calls" not in self.message:
            return False
        tool_calls = self.message.tool_calls
        for tool_call in tool_calls:
            if "answer" not in tool_call:
                return True
        return False

    @property
    def tool_calls( self ):
        if "tool_calls" in self.message:
            return self.message.tool_calls
        return []

    @property
    def tool_calls_without_answer( self ):
        """
        regresa las tool calls sin respuestas
        """
        for tool_call in self.tool_calls:
            if "answer" not in tool_call:
                yield tool_call

    def answer_tools( self, chat ):
        tools = chat.tools_by_name
        for tool_call in self.tool_calls_without_answer:
            tool = tools[ tool_call.function.name ]
            answer = tool( **tool_call.function.arguments )
            tool_call.answer = answer

    def __str__( self ):
        return f"{self.message.role}: {self.message.content}"
