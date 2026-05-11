from tests.test_chat import google_search, Model_with_tools


class Test_interface( Model_with_tools ):
    def setUp( self ):
        super().setUp()
        self.chat.tools.append( google_search )
        self.tool_function = {
            'function': {
                'arguments': {
                    'text': 'Lelush en ' 'Chuang'
                },
                'index': 0,
                'name': 'google search'
            },
            'id': 'call_4ibkd5mi'
        }

        self.tool_call = {
            'content': '',
            'role': 'assistant',
            'tool_calls': [ self.tool_function ]
        }

    def test_response_of_write_cast_to_string_should_be_message( self ):
        response = self.chat.write( self.question )
        message = str( response[0] )
        self.assertTrue( message.endswith( response[0].message.content ) )
        self.assertTrue( message.startswith( response[0].message.role ) )

    def test_write_with_tools_should_return_the_answer_tool( self ):
        response = self.chat.write( self.question )
        self.assertTrue( response[0].message.tool_calls[0].answer )
        self.assertEqual( response[1].message.role, "assistant" )
        self.assertEqual(
            response[1].message.content,
            (
                "Espero que la información sea útil. ¿Hay algo más en "
                "lo que pueda ayudarte?"
            )
        )
