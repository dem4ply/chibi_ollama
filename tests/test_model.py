from vcr_unittest import VCRTestCase
from chibi_ollama.model import Model


class Test_model( VCRTestCase ):
    def setUp( self ):
        super().setUp()
        self.model = Model( "deepseek-r1" )

    def test_model_can_run_generate( self ):
        result = self.model.generate( "hola" )
        import pdb
        pdb.set_trace()
        self.assertTrue( result )
        self.assertIsInstance( result, dict )
