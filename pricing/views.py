from django.shortcuts import render
from services.models import Service  # use Service model directly

def pricing_view(request):
    # get all services dynamically
    services = Service.objects.all()
    return render(request, 'pricing/pricing.html', {'services': services})
