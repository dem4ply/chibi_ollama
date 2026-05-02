import datetime
from marshmallow import Schema, INCLUDE, fields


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


class Message( Schema ):
    content = fields.String()
    role = fields.String()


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

    class Meta:
        unknown = INCLUDE
