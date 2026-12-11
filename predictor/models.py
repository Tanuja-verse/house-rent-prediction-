from django.db import models

# Create your models here.

from django.db import models

class PredictionRecord(models.Model):

    location = models.CharField(max_length=100)
    area_sqft = models.IntegerField()
    furnishing = models.CharField(max_length=50)
    floor_number = models.IntegerField()
    total_floors = models.IntegerField()
    building_age = models.IntegerField()
    bathrooms = models.IntegerField()
    parking = models.CharField(max_length=10)
    metro_distance_km = models.FloatField()
    property_type = models.CharField(max_length=50)

    predicted_rent = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.location
