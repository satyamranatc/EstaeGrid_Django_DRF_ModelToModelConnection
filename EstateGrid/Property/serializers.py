from rest_framework.serializers import ModelSerializer
from .models import Property
from City.serializers import CitySerializer

class PropertySerializer(ModelSerializer):
    cityId = CitySerializer()
    class Meta:
        model = Property
        fields = '__all__'