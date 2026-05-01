#!/usr/bin/env python
# -*- coding: utf-8 -*-
import unittest
from chibi_ollama.api import Ollama_api


class Test_chibi_ollama( unittest.TestCase ):
    def setUp( self ):
        pass

    def tearDown( self ):
        pass

    def test_generate_endpoint_is_the_expected( self ):
        endpoint = Ollama_api().generate
        self.assertTrue(
            endpoint.endswith( "/api/generate" ) )
