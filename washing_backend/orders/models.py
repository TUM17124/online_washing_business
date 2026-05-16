from django.db import models
from django.contrib.auth.models import User

class PickupRequest(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    address = models.CharField(max_length=255)
    building = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    pickup_time = models.DateTimeField()
    status = models.CharField(max_length=50, default="Pending")

    # Driver tracking fields
    driver_name = models.CharField(max_length=100, blank=True, null=True)
    driver_lat = models.FloatField(blank=True, null=True)
    driver_lng = models.FloatField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.address} ({self.pickup_time})"
