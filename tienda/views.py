from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.template.loader import render_to_string
from .models import Producto, Tarea, Perfil
from .forms import AvatarForm

# Lista y filtrado de tareas
@login_required
def productos(request):
    filtro = request.GET.get('filtro', 'todas')
    if filtro == 'completadas':
        tareas = Tarea.objects.filter(usuario=request.user, estado='completada').order_by('-creada')
    elif filtro == 'pendientes':
        tareas = Tarea.objects.filter(usuario=request.user, estado='pendiente').order_by('-creada')
    else:
        tareas = Tarea.objects.filter(usuario=request.user).order_by('-creada')
    
    perfil = request.user.perfil
    return render(request, 'tienda/productos.html', {
        'tareas': tareas,
        'filtro': filtro,
        'usuario': request.user,
        'perfil': perfil
    })

# Crear tarea
@login_required
def crear_tarea(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        descripcion = request.POST.get('descripcion')
        fecha_limite = request.POST.get('fecha_limite')
        tarea = Tarea(
            usuario=request.user,
            titulo=titulo,
            descripcion=descripcion,
            fecha_limite=fecha_limite if fecha_limite else None
        )
        tarea.save()
    return redirect('productos')

# Marcar como completada
@login_required
def completar_tarea(request, tarea_id):
    tarea = Tarea.objects.get(id=tarea_id, usuario=request.user)
    tarea.estado = 'completada'
    tarea.save()
    return redirect('productos')

# Eliminar tarea
@login_required
def eliminar_tarea(request, tarea_id):
    tarea = Tarea.objects.get(id=tarea_id, usuario=request.user)
    tarea.delete()
    return redirect('productos')

def home(request):
    if request.method == 'POST':
        if 'login' in request.POST:
            username = request.POST.get('username')
            password = request.POST.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('productos')
            else:
                error = 'Usuario o contraseña incorrectos.'
                return render(request, 'tienda/login.html', {'error': error})
        elif 'register' in request.POST:
            return redirect('registro')
    return render(request, 'tienda/login.html')

def registro(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        email = request.POST.get('email')
        password = request.POST.get('password')
        if User.objects.filter(username=nombre).exists():
            error = 'El nombre de usuario ya existe.'
            return render(request, 'tienda/registro.html', {'error': error})
        if User.objects.filter(email=email).exists():
            error = 'El correo ya está registrado.'
            return render(request, 'tienda/registro.html', {'error': error})
        user = User.objects.create_user(username=nombre, email=email, password=password)
        login(request, user)
        return redirect('productos')
    return render(request, 'tienda/registro.html')

def lista_productos(request):
    productos = Producto.objects.all()
    return render(request, 'tienda/lista_productos.html', {'productos': productos})

def ver_sesion(request):
    nombre = request.session.get('nombre', 'Invitado')
    return HttpResponse(f"Hola, {nombre}!")

# PERFIL DE USUARIO
@login_required
def perfil(request):
    perfil_usuario = request.user.perfil
    user = request.user
    modo_avatar = request.GET.get('cambiar_avatar') == '1'
    opciones_avatar = Perfil._meta.get_field('avatar').choices  # <-- PASA LAS OPCIONES AL CONTEXTO

    if request.method == 'POST':
        if 'cancelar' in request.POST:
            return redirect('productos')
        nombre = request.POST.get('nombre')
        email = request.POST.get('email')
        avatar = request.POST.get('avatar')
        cambios = False
        if nombre and nombre != user.username:
            user.username = nombre
            cambios = True
        if email and email != user.email:
            user.email = email
            cambios = True
        if avatar and avatar != perfil_usuario.avatar:
            perfil_usuario.avatar = avatar
            cambios = True
        if cambios:
            user.save()
            perfil_usuario.save()
        # Si está en modo avatar, volver a perfil, si no, a productos
        if modo_avatar:
            return redirect('perfil')
        else:
            return redirect('productos')
    return render(request, 'tienda/perfil.html', {
        'usuario': user,
        'perfil': perfil_usuario,
        'modo_avatar': modo_avatar,
        'opciones_avatar': opciones_avatar,  # <-- PASA AL CONTEXTO
    })

# Cerrar sesión
def cerrar_sesion(request):
    logout(request)
    return redirect('home')
