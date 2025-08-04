from django.db.models.signals import post_save
from django.contrib.auth.models import User
from django.dispatch import receiver
from .models import Perfil

@receiver(post_save, sender=User)
def crear_o_asegurar_perfil(sender, instance, **kwargs):
    # Asegura que el usuario tenga un perfil asociado; lo crea si no existe
    Perfil.objects.get_or_create(user=instance)
