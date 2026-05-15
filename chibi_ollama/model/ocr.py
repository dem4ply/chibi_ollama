from chibi_ollama.model import Model


class OCR( Model ):
    def b64img_to_text( self, images ):
        raise NotImplementedError( "funcion abstracta" )

    def img_to_text( self, images ):
        raise NotImplementedError( "funcion abstracta" )


class Deepseek_ocr( OCR ):
    name = "deepseek-ocr"

    def b64img_to_text( self, images ):
        if not isinstance( images, list ):
            images = [ images ]
        response = self.generate( "Free OCR.", b64_images=images )
        return response.response

    def img_to_text( self, images ):
        if not isinstance( images, list ):
            images = [ images ]
        response = self.generate( "Free OCR.", images=images )
        return response.response


default = Deepseek_ocr()
