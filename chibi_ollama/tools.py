from chibi_atlas import Chibi_atlas


class Function( Chibi_atlas ):
    def __init__( self, *args, **kw ):
        self[ "name" ] = None
        self[ "function" ] = None
        self.parameters = Params()
        super().__init__( *args, **kw )

    @property
    def name( self ):
        return self[ "name" ]

    @name.setter
    def name( self, value ):
        self[ "name" ] = value

    @property
    def params( self ):
        return self.parameters

    def to_dict( self ):
        result = Chibi_atlas()
        result.type = "function"
        result.function = Chibi_atlas()
        result.function.name = self.name
        result.function.description = self.description
        result.function.parameters = self.params.to_dict()
        return result

    def __call__( self, *args, **kw ):
        if self.function is None:
            raise ValueError(
                f"no se asigno la funcion a llamar para {self.name}" )
        if args:
            raise NotImplementedError(
                f"no esta implementado que use args ({args})"
            )
        return self.function( *kw )


class Params( Chibi_atlas ):
    def __getattr__( self, name ):
        try:
            attr = super().__getattr__( name )
            return attr
        except AttributeError:
            attr = self.__setattr__( name, Param( name ) )
            return self[ name ]

    def __setattr__( self, name, value ):
        return super().__setattr__( name, value )

    def to_dict( self ):
        result = Chibi_atlas()
        result.type = "object"
        required = [ k for k, v in self.items() if v.required ]
        result.required = required
        result.properties = Chibi_atlas()
        for k, v in self.items():
            result.properties[ k ] = v.to_dict()
        return result


class Param( Chibi_atlas ):
    def __getattr__( self, name ):
        try:
            attr = super().__getattr__( name )
            return attr
        except AttributeError:
            attr = self.__setattr__( name, Chibi_atlas( name ) )
            return self[ name ]

    def __setattr__( self, name, value ):
        return super().__setattr__( name, value )

    @property
    def required( self ):
        try:
            return self[ 'required' ]
        except KeyError:
            return False

    @required.setter
    def required( self, value ):
        self[ "required" ] = value

    def to_dict( self ):
        result = Chibi_atlas( dict( self ) )
        del result[ "required" ]
        return result


class Tool_question( Chibi_atlas ):
    pass
