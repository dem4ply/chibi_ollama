from vcr_unittest import VCRTestCase
from chibi_ollama.model import Model
from chibi_ollama.chat import Chat, Chat_history
from chibi_ollama.tools import Function


def search_google( *kw ):
    return (
        "Lelush (nombre real: Vladislav Ivanov) fue uno de los participantes "
        "más virales de CHUANG 2021, aunque irónicamente él no "
        "quería estar ahí." )


google_search = Function()
google_search.name = "google search"
google_search.description = "hace busquedas usando el motor de google"
google_search.params.text.type = "string"
google_search.params.text.description = "texto a buscar"
google_search.params.text.required = True
google_search.function = search_google


class Model_with_tools( VCRTestCase ):
    def setUp( self ):
        super().setUp()
        self.model = Model( "llama3.1" )
        self.model.options.seed = 86
        self.model.options.temperature = 0
        self.chat = self.model.chat()
        self.question = "busca en google sobre Lelush en Chuang"


class Test_model_with_tools( Model_with_tools ):
    def test_chat_answers_should_be_lists( self ):
        response = self.chat.write( self.question )
        self.assertIsInstance( response, list )

    def test_chat_answers_should_be_instanaces_chat_history( self ):
        response = self.chat.write( self.question )
        self.assertIsInstance( response[0], Chat_history )
        self.assertTrue( self.chat.history )
        for history in self.chat.history:
            self.assertIsInstance( history, Chat_history )

    def test_chat_answers_should_have_chat_instance( self ):
        response = self.chat.write( self.question )
        self.assertIs( response[0].chat, self.chat )

    def test_ask_to_do_google_search_with_tools( self ):
        self.chat.tools.append( google_search )
        response = self.chat.write( self.question )
        response = response[0]
        self.assertIn( "tool_calls", response.message )
        self.assertIsInstance( response.message.tool_calls, list )
        self.assertTrue( response.message.tool_calls )
        for tool_call in response.message.tool_calls:
            self.assertIn( "id", tool_call )
            self.assertTrue( tool_call.id )
            self.assertIn( "function", tool_call )
            self.assertIn( "index", tool_call.function )
            self.assertIn( "name", tool_call.function )
            self.assertIn( "arguments", tool_call.function )
            self.assertTrue( tool_call.function.arguments )

    def test_write_on_chat_should_work( self ):
        response = self.chat.write( "hola" )
        self.assertTrue( response )

    def test_write_messages_ask_about_tools( self ):
        response_1 = self.chat.write( "hola" )
        response_2 = self.chat.write( "cuales herramientas puedes usar" )
        self.assertTrue( response_1 )
        self.assertTrue( response_2 )

    def test_ask_to_do_a_google_search( self ):
        response_1 = self.chat.write( "hola" )
        response = self.chat.write( self.question )
        self.assertTrue( response_1 )
        self.assertTrue( response )

    def test_when_call_write_add_the_message_into_history( self ):
        response = self.chat.write( "hola" )
        self.assertEqual( self.chat.history[0].message.role, "user" )
        self.assertEqual( self.chat.history[0].message.content, "hola" )
        self.assertEqual( self.chat.history[1].message.role, "assistant" )
        self.assertEqual(
            self.chat.history[1].message.content,
            "¡hola! ¿En qué puedo ayudarte hoy?" )
        self.assertTrue( response )

    def test_with_tool_call_can_run_answer_tools( self ):
        self.chat.tools.append( google_search )
        response = self.chat.write( self.question )
        self.assertIn( "tool_calls", response[0].message )
        self.assertTrue( response[0].message.tool_calls )
        self.chat.answer_tools_calls()
        self.assertTrue( self.chat.history )
        for history in self.chat.history:
            tool_calls = history.tool_calls
            for tool_call in tool_calls:
                self.assertIn( "answer", tool_call )

    def test_with_tool_call_messages_should_add_tool_calls( self ):
        self.chat.tools.append( google_search )
        response = self.chat.write( self.question )
        self.assertIn( "tool_calls", response[0].message )
        self.assertTrue( response[0].message.tool_calls )
        self.chat.answer_tools_calls()
        self.assertTrue( self.chat.messages )
        last_message = self.chat.messages[-2]
        self.assertIn( "role", last_message )
        self.assertIn( "tool_name", last_message )
        self.assertIn( "content", last_message )
        self.assertIn( "tool_id", last_message )
        self.assertEqual( last_message.role, "tool" )
        self.assertEqual( last_message.tool_name, "google search" )
        self.assertTrue( last_message.tool_id )
        self.assertTrue( last_message.content )

    def test_answer_tools_calls_should_return_answer( self ):
        self.chat.tools.append( google_search )
        response = self.chat.write( self.question )
        self.assertIn( "tool_calls", response[0].message )
        self.assertTrue( response[0].message.tool_calls )
        response = self.chat.answer_tools_calls()
        self.assertTrue( self.chat.messages )
        last_message = self.chat.messages[-2]
        self.assertIn( "role", last_message )
        self.assertIn( "tool_name", last_message )
        self.assertIn( "content", last_message )
        self.assertIn( "tool_id", last_message )
        self.assertEqual( last_message.role, "tool" )
        self.assertEqual( last_message.tool_name, "google search" )
        self.assertTrue( last_message.tool_id )
        self.assertTrue( last_message.content )
