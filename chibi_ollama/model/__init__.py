import base64
from chibi_atlas import Chibi_atlas
from chibi_ollama.api import Ollama_api
from chibi_ollama.chat import Chat
from chibi.file import Chibi_path


class Model:
    name = None

    def __init__( self, name=None, think=False ):
        if name is None:
            name = self.name

        self.name = name
        self.think = think
        self.options = Chibi_atlas()

    def build_generate_input( self, prompt, images=None, b64_images=None ):
        data = Chibi_atlas()
        data.model = self.name
        data.think = self.think
        data.prompt = prompt
        if images:
            data.images = self.encode_images( images )
        if b64_images:
            if not isinstance( b64_images, list ):
                b64_images = [ b64_images ]
            data.setdefault( "images", [] ).extend( b64_images )
        data.stream = False
        if self.options:
            data.options = self.options
        return data

    def generate( self, prompt, images=None, b64_images=None ):
        """
        llama la funcion generate del api para el modelo

        Parameters
        ----------
        prompt: str
        images: Chibi_path or list of Chibi_path
        """
        data = self.build_generate_input(
            prompt, images=images, b64_images=b64_images )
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

    def encode_images( self, images ):
        """
        encodifica las images a base64

        Parameters
        ----------
        images: Chibi_path or list of Chibi_path
        """
        if isinstance( images, Chibi_path ):
            images = [ images ]

        result = []
        for image in images:
            image_file = image.open( is_binary=True )
            result.append(
                base64.b64encode( image_file.read() ).decode( "utf-8" ) )
        return result
