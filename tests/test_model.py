from vcr_unittest import VCRTestCase
from chibi_ollama.model import Model
from chibi_ollama.chat import Chat


class Test_model( VCRTestCase ):
    def setUp( self ):
        super().setUp()
        self.model = Model( "deepseek-r1" )

    def test_model_can_run_generate( self ):
        result = self.model.generate( "hola" )
        self.assertTrue( result )
        self.assertIsInstance( result, dict )

    def test_model_chat_return_a_instance_of_chat( self ):
        chat = self.model.chat()
        self.assertIsInstance( chat, Chat )
