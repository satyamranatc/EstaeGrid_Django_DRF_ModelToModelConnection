from django.db import models
from State.models import State

# Create your models here.

class City(models.Model):
    name = models.CharField(max_length=50)
    poster = models.CharField(max_length=350)
    stateId = models.ForeignKey(State, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.name