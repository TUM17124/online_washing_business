from django.db import models
from django.contrib.auth.models import User

class PickupRequest(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    address = models.CharField(max_length=255)
    pickup_time = models.DateTimeField()
    status = models.CharField(max_length=50, default="Pending")
