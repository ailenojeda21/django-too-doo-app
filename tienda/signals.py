from django.db.models.signals import post_save
from django.contrib.auth.models import User
from django.dispatch import receiver
from .models import Perfil

@receiver(post_save, sender=User)
def crear_o_asegurar_perfil(sender, instance, created, **kwargs):
    if created:
        # Si se crea el user, creamos su perfil
        Perfil.objects.create(user=instance)
    else:
        # Si no se creó, nos aseguramos de que exista (para usuarios previos)
        Perfil.objects.get_or_create(user=instance)
