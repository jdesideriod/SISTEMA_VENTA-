from .models import DetalleFactura, Factura, SecuenciaFactura
from django.contrib import admin


@admin.register(SecuenciaFactura)
class SecuenciaFacturaAdmin(admin.ModelAdmin):
    list_display = ['year', 'correlativo']
