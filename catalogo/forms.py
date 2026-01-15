from django import forms
from django.forms import inlineformset_factory
from .models import Producto, Categoria, DetalleProducto

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'marca', 'precio', 'stock', 'categoria', 'detalles_texto']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'marca': forms.TextInput(attrs={'class': 'form-control'}),
            'precio': forms.NumberInput(attrs={'class': 'form-control'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control'}),
            'categoria': forms.Select(attrs={'class': 'form-select'}),
            'detalles_texto': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
        }

# Formulario para las filas de detalles (hijos)
class DetalleForm(forms.ModelForm):
    class Meta:
        model = DetalleProducto
        fields = ['clave', 'valor']
        widgets = {
            'clave': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Color'}),
            'valor': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Blanco'}),
        }

# Fábrica de Formsets (Permite editar N detalles a la vez)
DetalleProductoFormSet = inlineformset_factory(
    Producto, DetalleProducto, form=DetalleForm, extra=3, can_delete=True
)