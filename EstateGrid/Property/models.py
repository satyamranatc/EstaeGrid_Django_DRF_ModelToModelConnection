from django.db import models
from City.models import City
# Create your models here.

type = [
        ('Apartment', 'Apartment'),
        ('Flat', 'Flat'),
        ('House', 'House'),
        ('Land', 'Land'),
        ]
class Property(models.Model):
    name = models.CharField(max_length=50)
    poster = models.CharField(max_length=350)
    type = models.CharField(max_length=50, choices=type, default='Apartment')
    cityId = models.ForeignKey(City, on_delete=models.CASCADE, null=True)