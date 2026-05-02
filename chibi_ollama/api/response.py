from chibi_requests import Response
from .serializers import (
    Generate as Generate_serializer,
    Chat as Chat_serializer,
)


class Generate( Response ):
    serializer = Generate_serializer


class Chat( Response ):
    serializer = Chat_serializer
