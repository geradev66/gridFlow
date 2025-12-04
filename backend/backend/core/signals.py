
#importante para la creacion de nuevos perfiles con campos personalizados
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import UserProfile

def crear_profile(sender, instance, created, **kwargs):
    return None

@receiver(post_save, sender=User)
def guardar_profile(sender, instance, **kwargs):
    instance.userprofile.save()
