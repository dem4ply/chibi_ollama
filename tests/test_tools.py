import unittest
from vcr_unittest import VCRTestCase
from chibi_ollama.model import Model
from chibi_ollama.chat import Chat
from chibi_ollama.tools import Function, Tool_question
from chibi_atlas import Chibi_atlas


expected_google_search= {
  'type': 'function',
  'function': {
    'name': 'google search',
    'description': 'hace busquedas usando el motor de google',
    'parameters': {
      'type': 'object',
      'required': [ 'text' ],
      'properties': {
        'text': {'type': 'string', 'description': 'texto a buscar'},
      },
    },
  },
}

google_search = Function()
google_search.name = "google search"
google_search.description = "hace busquedas usando el motor de google"
google_search.params.text.type = "string"
google_search.params.text.description = "texto a buscar"
google_search.params.text.required = True


class Test_tools( unittest.TestCase ):
    def test_google_search_to_dict_should_return_expected( self ):
        result = google_search.to_dict()
        self.assertEqual( result, expected_google_search )


class Test_tools_question( unittest.TestCase ):
    def setUp( self ):
        self.example = Chibi_atlas( {
            'function': {
                'arguments': {'text': 'Lelush en Chuang'},
                'index': 0,
                'name': 'google search'},
            'id': 'call_na685far'
        } )

    def test_should_parse_as_expected( self ):
        result = Tool_question( self.example )
        self.assertEqual( result.id, self.example.id )
