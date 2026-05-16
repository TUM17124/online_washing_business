from rest_framework import viewsets
from .models import PickupRequest
from .serializers import PickupRequestSerializer

class PickupRequestViewSet(viewsets.ModelViewSet):
    queryset = PickupRequest.objects.all()
    serializer_class = PickupRequestSerializer
