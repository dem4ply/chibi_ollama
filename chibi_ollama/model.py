from chibi_atlas import Chibi_atlas
from chibi_ollama.api import Ollama_api
from chibi_ollama.chat import Chat


class Model:
    def __init__( self, name, think=False ):
        self.name = name
        self.think = think

    def generate( self, prompt ):
        """
        llama la funcion generate del api para el modelo
        """
        data = Chibi_atlas()
        data.model = self.name
        data.think = self.think
        data.prompt = prompt
        data.stream = False

        response = self.api.generate.post( json=data )
        return response.native

    def chat( self ):
        """
        contrulle un chat para el modelo
        """
        data = Chibi_atlas()
        data.model = self.name
        data.think = self.think
        data.stream = False

        # response = self.api.generate.post( json=data )
        chat = Chat( self )
        return chat

    @property
    def api( self ):
        return Ollama_api()
