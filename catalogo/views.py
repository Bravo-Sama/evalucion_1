from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto, Categoria
from .forms import ProductoForm, CategoriaForm, DetalleProductoFormSet

# ==========================================
# GESTIÓN DE PRODUCTOS
# ==========================================

def lista_productos(request):
    """
    Vista principal. Maneja:
    1. Listado de productos.
    2. Buscador por nombre (q).
    3. Filtro por categoría (categoria_id).
    """
    query = request.GET.get('q')
    categoria_id = request.GET.get('categoria')
    
    # Optimizamos consultas (prefetch_related para los detalles)
    productos = Producto.objects.select_related("categoria").prefetch_related("detalles_extra")
    
    # Filtro 1: Texto (Buscador)
    if query:
        productos = productos.filter(nombre__icontains=query)
    
    # Filtro 2: Categoría (CORREGIDO: Ahora está alineado afuera, no adentro del if anterior)
    if categoria_id:
        productos = productos.filter(categoria__id=categoria_id)

    # Necesitamos las categorías para el desplegable del filtro
    categorias = Categoria.objects.all()

    return render(request, "catalogo/lista_productos.html", {
        "productos": productos,
        "query": query,
        "categorias": categorias,
        "categoria_seleccionada": int(categoria_id) if categoria_id else None
    })

def ver_producto(request, pk):
    """
    Muestra TODA la información de un producto específico (Detalle).
    """
    producto = get_object_or_404(Producto, pk=pk)
    return render(request, 'catalogo/detalle_producto.html', {'producto': producto})

def crear_producto(request):
    """
    Crea un producto y sus detalles técnicos usando Formsets.
    """
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        formset = DetalleProductoFormSet(request.POST)
        
        if form.is_valid() and formset.is_valid():
            producto = form.save()
            formset.instance = producto # Conectamos los detalles al producto padre
            formset.save()
            return redirect('lista_productos')
    else:
        form = ProductoForm()
        formset = DetalleProductoFormSet()
        
    return render(request, 'catalogo/form_producto.html', {
        'form': form, 'formset': formset, 'titulo': 'Crear Producto'
    })

def editar_producto(request, pk):
    """
    Edita un producto existente y sus detalles.
    """
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        formset = DetalleProductoFormSet(request.POST, instance=producto)
        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()
            return redirect('lista_productos')
    else:
        form = ProductoForm(instance=producto)
        formset = DetalleProductoFormSet(instance=producto)
        
    return render(request, 'catalogo/form_producto.html', {
        'form': form, 'formset': formset, 'titulo': 'Editar Producto'
    })

def eliminar_producto(request, pk):
    """
    Elimina un producto previa confirmación.
    """
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        producto.delete()
        return redirect('lista_productos')
    return render(request, 'catalogo/eliminar_producto.html', {'producto': producto})


# ==========================================
# GESTIÓN DE CATEGORÍAS (CRUD)
# ==========================================

def lista_categorias(request):
    """
    Muestra el panel de control de todas las categorías.
    """
    categorias = Categoria.objects.all()
    return render(request, 'catalogo/lista_categorias.html', {'categorias': categorias})

def crear_categoria(request):
    """
    Crea una nueva categoría.
    """
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_categorias') # Redirige a la lista de categorías
    else:
        form = CategoriaForm()
    
    return render(request, 'catalogo/form_categoria.html', {
        'form': form, 
        'titulo': 'Nueva Categoría'
    })

def editar_categoria(request, pk):
    """
    Edita una categoría existente.
    """
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            return redirect('lista_categorias')
    else:
        form = CategoriaForm(instance=categoria)
    
    return render(request, 'catalogo/form_categoria.html', {
        'form': form, 
        'titulo': 'Editar Categoría'
    })

def eliminar_categoria(request, pk):
    """
    Elimina una categoría previa confirmación.
    """
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        categoria.delete()
        return redirect('lista_categorias')
    return render(request, 'catalogo/eliminar_categoria.html', {'categoria': categoria})