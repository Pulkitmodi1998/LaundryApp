from django.contrib import admin
from .models import Pricing

class PricingAdmin(admin.ModelAdmin):
    list_display = ("name", "service", "price")
    list_filter = ("service",)

admin.site.register(Pricing, PricingAdmin)
