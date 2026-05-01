from chibi_requests import Response
from .serializers import Generate as Generate_serializer


class Generate( Response ):
    serializer = Generate_serializer
