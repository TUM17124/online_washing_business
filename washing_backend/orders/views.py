from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from rest_framework import viewsets 
from .models import PickupRequest                  
from .serializers import PickupRequestSerializer  

class PickupRequestViewSet(viewsets.ModelViewSet):
    queryset = PickupRequest.objects.all()
    serializer_class = PickupRequestSerializer

    @action(detail=True, methods=['post'])
    def update_driver_location(self, request, pk=None):
        pickup = self.get_object()
        driver_lat = request.data.get('driver_lat')
        driver_lng = request.data.get('driver_lng')

        if driver_lat and driver_lng:
            pickup.driver_lat = driver_lat
            pickup.driver_lng = driver_lng
            pickup.save()
            return Response({'status': 'driver location updated'})
        return Response({'error': 'Missing coordinates'}, status=status.HTTP_400_BAD_REQUEST)
