from django.db import models
from services.models import Service

class Pricing(models.Model):
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name="pricing_list")
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=7, decimal_places=2)
    unit = models.CharField(max_length=200, blank=True)
    point1 = models.CharField(max_length=255, blank=True)
    point2 = models.CharField(max_length=255, blank=True)
    point3 = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.name} ({self.service.title})"
