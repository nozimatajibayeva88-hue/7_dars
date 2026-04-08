from django.db import models
from pydantic_core.core_schema import model_schema


class Brand(models.Model):
    name = models.CharField(max_length=150)
    create_year = models.DateTimeField(auto_now_add=True)



    def __str__(self):
        return self.name

class Car(models.Model):
    name = models.CharField(max_length=100)
    color = models.CharField(max_length=50)
    create_year = models.DateTimeField(auto_now_add=True)
    price = models.DecimalField(max_digits=50, decimal_places=50)

    def __str__(self):
        return self.name
