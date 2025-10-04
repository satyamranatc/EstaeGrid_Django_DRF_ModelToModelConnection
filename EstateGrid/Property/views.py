from rest_framework.decorators import api_view
from rest_framework.response import Response

from .serializers import PropertySerializer
from .models import Property

@api_view(['GET'])
def propertyList(request):
    properties = Property.objects.all()
    serializer = PropertySerializer(properties, many=True)
    return Response(serializer.data)