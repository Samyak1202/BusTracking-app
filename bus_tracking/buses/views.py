from django.http import JsonResponse
from .models import BusStatus

def live_status(request, bus_id):
    status = BusStatus.objects.get(bus_id=bus_id)
    return JsonResponse({
        "latitude": status.latitude,
        "longitude": status.longitude,
        "status": status.status,
        "updated": status.updated_at
    })
