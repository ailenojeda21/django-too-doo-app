from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db import models
from django.contrib.auth.models import User


# Avatares predeterminados
AVATAR_CHOICES = [
    ("avatar1.png", "Avatar 1"),
    ("avatar2.png", "Avatar 2"),
    ("avatar3.png", "Avatar 3"),
  
]

# Perfil extendido para usuario
class Perfil(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.CharField(max_length=32, choices=AVATAR_CHOICES, default="avatar1.png")

    def __str__(self):
        return f"Perfil de {self.user.username}"

# Crear perfil automáticamente
@receiver(post_save, sender=User)
def crear_perfil_usuario(sender, instance, created, **kwargs):
    if created:
        Perfil.objects.create(user=instance)

@receiver(post_save, sender=User)
def guardar_perfil_usuario(sender, instance, **kwargs):
    instance.perfil.save()
from django.db import models


from django.contrib.auth.models import User

class Producto(models.Model):
    nombre = models.CharField(max_length=100)   # Nombre del producto
    precio = models.DecimalField(max_digits=8, decimal_places=2)  # Precio, con decimales
    stock = models.PositiveIntegerField()  # Cantidad disponible

    def __str__(self):
        return self.nombre


class Tarea(models.Model):
    ESTADO_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('completada', 'Completada'),
    ]
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    titulo = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    fecha_limite = models.DateField(null=True, blank=True)
    estado = models.CharField(max_length=12, choices=ESTADO_CHOICES, default='pendiente')
    creada = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo