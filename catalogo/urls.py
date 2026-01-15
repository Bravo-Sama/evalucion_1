from django.urls import path
from . import views

urlpatterns = [
    # --- RUTAS DE PRODUCTOS ---
    path('', views.lista_productos, name='lista_productos'),
    path('crear/', views.crear_producto, name='crear_producto'),
    path('editar/<int:pk>/', views.editar_producto, name='editar_producto'),
    path('eliminar/<int:pk>/', views.eliminar_producto, name='eliminar_producto'),

    # --- RUTAS DE CATEGORÍAS (¡ESTAS FALTABAN!) ---
    path('categorias/', views.lista_categorias, name='lista_categorias'),
    path('categoria/nueva/', views.crear_categoria, name='crear_categoria'),
    path('categoria/editar/<int:pk>/', views.editar_categoria, name='editar_categoria'),
    path('producto/<int:pk>/', views.ver_producto, name='ver_producto'), # <--- NUEVA
    path('categoria/eliminar/<int:pk>/', views.eliminar_categoria, name='eliminar_categoria'),
]