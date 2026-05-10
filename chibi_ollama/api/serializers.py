import datetime
from marshmallow import Schema, INCLUDE, fields, post_load
from marshmallow.experimental.context import Context
from chibi_ollama.tools import Tool_question
from chibi_ollama.chat import Chat_history
from chibi_marshmallow import fields as chibi_field


class TimeDelta( fields.TimeDelta ):
    WEEKS = "weeks"
    DAYS = "days"
    HOURS = "hours"
    MINUTES = "minutes"
    SECONDS = "seconds"
    MILLISECONDS = "milliseconds"
    MICROSECONDS = "microseconds"

    _unit_to_microseconds_mapping = {
        WEEKS: 1000000 * 60 * 60 * 24 * 7,
        DAYS: 1000000 * 60 * 60 * 24,
        HOURS: 1000000 * 60 * 60,
        MINUTES: 1000000 * 60,
        SECONDS: 1000000,
        MILLISECONDS: 1000,
        MICROSECONDS: 1,
        'nanoseconds': 0.001,
    }

    def _serialize( self, value, attr, obj, **kw ):
        if self.precision == "nanoseconds":
            from marshmallow import utils
            microseconds = utils.timedelta_to_microseconds(value)
            return microseconds * 1000

        else:
            return super()._serialize( value, attr, obj, **kw )

    def _deserialize( self, value, attr, data, **kw ):
        if self.precision == "nanoseconds":
            kwargs = { 'microseconds': value / 1000 }
            try:
                return datetime.timedelta(**kwargs)
            except OverflowError as error:
                raise self.make_error("invalid") from error
        else:
            return super()._deserialize( value, attr, data, **kw )


class Generate( Schema ):
    context = fields.List( fields.Integer )
    created_at = fields.DateTime()
    done = fields.Boolean()
    done_reason = fields.String()
    eval_count = fields.Integer()
    eval_duration = TimeDelta( 'nanoseconds' )
    load_duration = TimeDelta( 'nanoseconds' )
    model = fields.String()
    prompt_eval_count = fields.Integer()
    prompt_eval_duration = TimeDelta( 'nanoseconds' )
    response = fields.String()
    total_duration = TimeDelta( 'nanoseconds' )
    thinking = fields.String()

    class Meta:
        unknown = INCLUDE


class Tool_call_function( Schema ):
    index = fields.Integer()
    name = fields.String()
    arguments = fields.Dict()

    class Meta:
        unknown = INCLUDE


class Tool_call( Schema ):
    id = fields.String()
    function = fields.Nested( Tool_call_function )

    class Meta:
        unknown = INCLUDE

    @post_load
    def build_tool_question( self, data, many, **kw ):
        if many:
            # result = [ Tool_question( dict( d ) ) for d in data ]
            result = Tool_question( dict( data ) )
        else:
            result = Tool_question( dict( data ) )
        return result


class Message( Schema ):
    content = fields.String()
    role = fields.String()
    tool_calls = fields.Nested( Tool_call, many=True )

    class Meta:
        unknown = INCLUDE


class Chat( Schema ):
    created_at = fields.DateTime()
    done = fields.Boolean()
    done_reason = fields.String()
    eval_count = fields.Integer()
    eval_duration = TimeDelta( 'nanoseconds' )
    load_duration = TimeDelta( 'nanoseconds' )
    model = fields.String()
    message = fields.Nested( Message )
    prompt_eval_count = fields.Integer()
    prompt_eval_duration = TimeDelta( 'nanoseconds' )
    total_duration = TimeDelta( 'nanoseconds' )
    thinking = fields.String()
    chat = chibi_field.Context()


    class Meta:
        unknown = INCLUDE

    @post_load
    def build_tool_question( self, data, many, **kw ):
        if many:
            raise NotImplementedError
            result = Chat_history( data )
        else:
            result = Chat_history( data )
        return result
