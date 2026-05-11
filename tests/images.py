from vcr_unittest import VCRTestCase
from chibi_ollama.model import Model
from chibi.file import Chibi_path


class Test_model_ocr( VCRTestCase ):
    def setUp( self ):
        super().setUp()
        self.model = Model( "deepseek-ocr" )
        self.images_path = Chibi_path( "tests/capcha.png" )

    def test_encode_image_return_list_when_is_chibi_path( self ):
        images = self.model.encode_images( self.images_path )
        self.assertTrue( images )
        self.assertIsInstance( images, list )
        for image in images:
            self.assertIsInstance( image, str )

    def test_encode_image_return_list_when_is_list( self ):
        images = self.model.encode_images( [ self.images_path ] )
        self.assertTrue( images )
        self.assertIsInstance( images, list )
        for image in images:
            self.assertIsInstance( image, str )

    def test_ocr_should_return_expected_value( self ):
        response = self.model.generate(
            "Free OCR.", images=self.images_path )
        self.assertTrue( response )
        self.assertEqual( response.response, "7mx8x" )

    def test_chat_can_send_images_to_ocr( self ):
        chat = self.model.chat()
        response = chat.write( "Free OCR.", images=self.images_path )
        self.assertTrue( response )
        self.assertEqual( response[0].message.content, "7mx8x" )
