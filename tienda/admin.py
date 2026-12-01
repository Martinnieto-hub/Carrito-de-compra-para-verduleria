from django.contrib import admin
from.models import Producto

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = (
        'nombre',
        'modalidad_venta',
        'precio',
        'disponible'
    )

    list_filter = (
        'modalidad_venta',
        'disponible'
    )

    search_fields = ('nombre',)

    ordering = ('nombre',)
