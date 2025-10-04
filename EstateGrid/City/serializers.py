from rest_framework.serializers import ModelSerializer
from .models import City
from State.serializers import StateSerializer
class CitySerializer(ModelSerializer):
    stateId = StateSerializer()
    class Meta:
        model = City
        fields = '__all__'