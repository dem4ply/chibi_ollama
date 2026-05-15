import unittest
from vcr_unittest import VCRTestCase
from chibi_ollama.model import Model
from chibi_ollama.model.ocr import Deepseek_ocr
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


class Test_model_deepseek_ocr( VCRTestCase ):
    def setUp( self ):
        super().setUp()
        self.model = Deepseek_ocr()
        self.images_path = Chibi_path( "tests/capcha.png" )

    def test_b64img_to_text( self ):
        encode = self.model.encode_images( self.images_path )
        result = self.model.b64img_to_text( encode )
        self.assertEqual( result, "7mx8x" )

    def test_b64img_to_text_single_string( self ):
        encode = self.model.encode_images( self.images_path )
        result = self.model.b64img_to_text( encode[0] )
        self.assertEqual( result, "7mx8x" )

    def test_img_to_text( self ):
        result = self.model.img_to_text( self.images_path )
        self.assertEqual( result, "7mx8x" )


class Test_default_exists( unittest.TestCase ):
    def test_ocr_default_can_be_imported( self ):
        from chibi_ollama.model.ocr import default
        self.assertTrue( default )
        self.assertIsInstance( default, Model )
