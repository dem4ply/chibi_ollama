from chibi_requests import Response
from .serializers import (
    Generate as Generate_serializer,
    Chat as Chat_serializer,
)


class Ollama_response( Response ):
    is_raise_when_no_ok = True

    def raise_when_no_ok( self ):
        if not self.is_raise_when_no_ok or self.ok:
            return
        super().raise_when_no_ok()


class Generate( Ollama_response ):
    serializer = Generate_serializer


class Chat( Ollama_response ):
    serializer = Chat_serializer
