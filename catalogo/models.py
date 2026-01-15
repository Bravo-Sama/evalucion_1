from django.db import models
from django.core.validators import MinValueValidator # Para validar >= 0

class Categoria(models.Model):
    # Requisito Rúbrica: Categorías únicas
    nombre = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    marca = models.CharField(max_length=100, blank=True, null=True)
    
    # Requisito Rúbrica: Precio > 0 (Al menos 1)
    precio = models.IntegerField(validators=[MinValueValidator(1)])
    
    # Requisito Rúbrica: Stock >= 0
    stock = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE,
        related_name="productos"
    )
    # Campo opcional para descripción larga
    detalles_texto = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre

class DetalleProducto(models.Model):
    """
    Modelo para detalles técnicos extra (Clave/Valor).
    Ej: Color: Rojo, Peso: 2kg.
    """
    producto = models.ForeignKey(
        Producto,
        on_delete=models.CASCADE,
        related_name="detalles_extra"
    )
    clave = models.CharField(max_length=100)
    valor = models.CharField(max_length=255)
    
    def __str__(self):
        return f"{self.clave}: {self.valor}"