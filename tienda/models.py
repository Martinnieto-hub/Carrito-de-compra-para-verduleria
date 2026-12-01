from django.db import models

class Producto(models.Model):
    class ModalidadVenta(models.TextChoices):
        PESO = 'PESO', 'Por kilogramo'
        UNIDAD = 'UNIDAD', 'Por unidad'
    
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    precio = models.DecimalField(
        max_digits=10, 
        decimal_places=2
    )

    modalidad_venta = models.CharField(
        max_length=6,
        choices=ModalidadVenta.choices,
        default=ModalidadVenta.PESO
    )

    disponible = models.BooleanField(default=True)
    
    def __str__(self):
        return self.nombre
# Create your models here.
