from django.db import models
from django.contrib.auth.models import User



#modelo para el perfil de usuario
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    # Otros campos de perfil de usuario, como dirección, teléfono, etc.
    fecha_nacimiento = models.DateField(null=True, blank=True)
    telefono = models.CharField(max_length=20, null=True, blank=True)
    domicilio = models.TextField(null=True, blank=True)
    pais = models.CharField(max_length=100, null=True, blank=True)
    estado = models.CharField(max_length=100, null=True, blank=True)
    notas = models.TextField(null=True, blank=True)
    imagen = models.ImageField(upload_to='profile_images/', null=True, blank=True)
    nombre = models.CharField(max_length=100, null=True, blank=True)
    correo = models.EmailField(max_length=100, null=True, blank=True)

    def __str__(self):
        return self.user.username

# Create your models here.
class Cliente(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    phone = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Proyectos(models.Model):
    #name que sea foranea ligada con servicios y que muestre el nombre del servicio
    name = models.CharField(max_length=100)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    servicio = models.ForeignKey('Servicios', on_delete=models.CASCADE, null=True, blank=True)
    description = models.TextField()
    status = models.CharField(max_length=100)
    fecha_creacion = models.DateField()
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()

    def __str__(self):
        return self.name

class Servicios(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    duration = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Cotizacion(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    fecha = models.DateField(auto_now_add=True)
    notas = models.TextField(blank=True, null=True)
    iva = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    estado = models.CharField(max_length=100, default='pendiente')
    creado = models.DateTimeField(auto_now_add=True)

    def __str__(self):
            return f"COT-{self.id} ({self.cliente.name})"


class CotizacionItem(models.Model):
    cotizacion = models.ForeignKey(Cotizacion, on_delete=models.CASCADE)
    servicio = models.ForeignKey(Servicios, on_delete=models.CASCADE)
    descripcion = models.TextField(blank=True, null=True)
    cantidad = models.PositiveIntegerField(default=1)
    precio_unitario = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.servicio.name} x {self.cantidad}"

