from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import UserProfile
from .models import Cliente
from .models import Proyectos
from .models import Servicios
from .models import Cotizacion
from .models import CotizacionItem



# Register your models here.
@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone')  # Ejemplo: Mostrar ID, Nombre, Email y Teléfono
    search_fields = ('name', 'email', 'phone')  # Habilitar búsqueda por Nombre, Email y Teléfono
    list_filter = ('name', 'email', 'phone')  # Añadir filtros por Nombre, Email y Teléfono
    ordering = ('-id',)  # Ordenar por ID descendente por defecto

@admin.register(Proyectos)
class ProyectosAdmin(admin.ModelAdmin):
    list_display = ('name', 'cliente', 'servicio', 'description', 'status', 'fecha_creacion', 'fecha_inicio', 'fecha_fin')  # Ejemplo: Mostrar ID, Nombre, Email y Teléfono
    search_fields = ('name', 'cliente__name', 'servicio__name', 'description', 'status')  # Habilitar búsqueda por Nombre, Email y Teléfono
    list_filter = ('name', 'cliente__name', 'servicio__name', 'description', 'status', 'fecha_creacion', 'fecha_inicio', 'fecha_fin')  # Añadir filtros por Nombre, Email y Teléfono
    ordering = ('-id',)  # Ordenar por ID descendente por defecto

@admin.register(Servicios)
class ServiciosAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'duration')  # Ejemplo: Mostrar ID, Nombre, Email y Teléfono
    search_fields = ('name', 'description', 'duration')  # Habilitar búsqueda por Nombre, Email y Teléfono
    list_filter = ('name', 'description', 'duration')  # Añadir filtros por Nombre, Email y Teléfono
    ordering = ('-id',)  # Ordenar por ID descendente por defecto


#admin para el perfil de usuario se agregan campos nuevos
class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    fk_name = 'user'
    extra = 1
    max_num = 1

#admin para el perfil de usuario se agregan campos nuevos
class UserAdmin(BaseUserAdmin):
    inlines = (UserProfileInline,)


admin.site.unregister(User)
admin.site.register(User, UserAdmin)

@admin.register(Cotizacion)
class CotizacionAdmin(admin.ModelAdmin):
    list_display = ('cliente', 'total', 'estado', 'creado')  # Ejemplo: Mostrar ID, Nombre, Email y Teléfono
    search_fields = ('cliente__name', 'total')  # Habilitar búsqueda por Nombre, Email y Teléfono
    list_filter = ('cliente__name', 'total', 'estado', 'creado')  # Añadir filtros por Nombre, Email y Teléfono
    ordering = ('-id',)  # Ordenar por ID descendente por defecto


@admin.register(CotizacionItem)
class CotizacionItemAdmin(admin.ModelAdmin):
    list_display = ('cotizacion', 'servicio', 'descripcion', 'cantidad', 'precio_unitario', 'subtotal')  # Ejemplo: Mostrar ID, Nombre, Email y Teléfono
    search_fields = ('cotizacion__cliente__name', 'servicio__name', 'descripcion')  # Habilitar búsqueda por Nombre, Email y Teléfono
    list_filter = ('cotizacion__cliente__name', 'servicio__name', 'descripcion', 'cantidad', 'precio_unitario', 'subtotal')  # Añadir filtros por Nombre, Email y Teléfono
    ordering = ('-id',)  # Ordenar por ID descendente por defecto











