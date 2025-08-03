from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('registro/', views.registro, name='registro'),
    path('perfil/', views.perfil, name='perfil'),
    path('productos/', views.productos, name='productos'),
    path('tareas/crear/', views.crear_tarea, name='crear_tarea'),
    path('tareas/<int:tarea_id>/completar/', views.completar_tarea, name='completar_tarea'),
    path('tareas/<int:tarea_id>/eliminar/', views.eliminar_tarea, name='eliminar_tarea'),
    path('lista/', views.lista_productos, name='lista_productos'),
    path('versesion/', views.ver_sesion, name='ver_sesion'),
    path('cerrar/', views.cerrar_sesion, name='cerrar_sesion'),
]
