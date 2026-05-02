# -*- coding: utf-8 -*-
from chibi_api import Chibi_api
from chibi_api.chibi_api import Chibi_inner_api
from .response import Generate as Generate_response, Chat as Chat_response

from chibi.config import configuration

if not configuration.ollama.host:
    configuration.ollama.host = 'localhost:11434'

if not configuration.ollama.schema:
    configuration.ollama.schema = 'http'


class ollama_api_inner( Chibi_inner_api ):
    @property
    def generate( self ):
        url = self._build_url( "generate", response_class=Generate_response )
        return url

    @property
    def chat( self ):
        url = self._build_url( "chat", response_class=Chat_response )
        return url


class Ollama_api( Chibi_api ):
    inner_api_class = ollama_api_inner

    def __new__( cls, *args, **kw ):
        if cls.host is None:
            cls.host = configuration.ollama.host
        if cls.schema is None:
            cls.schema = configuration.ollama.schema
        return super().__new__( cls, *args, **kw )

    @property
    def generate( self ):
        return self.API.api.generate

    @property
    def chat( self ):
        return self.API.api.chat
