from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ClienteViewSet
from .views import ProyectosViewSet
from .views import ServiciosViewSet
from .views import CotizacionViewSet
from .views import CotizacionItemViewSet
from .views import cotizacion_pdf
from .views import MyProfileView





router = DefaultRouter()
router.register(r'clientes', ClienteViewSet, basename='cliente')
router.register(r'proyectos', ProyectosViewSet, basename='proyecto')
router.register(r'servicios', ServiciosViewSet, basename='servicio')
router.register(r'cotizaciones', CotizacionViewSet, basename='cotizacion')
router.register(r'cotizacion-items', CotizacionItemViewSet, basename='cotizacion-item')


urlpatterns = [

    path("", include(router.urls)),
    
    path('cotizaciones/<int:pk>/pdf/', cotizacion_pdf, name='cotizacion-pdf'),
    path('my-profile/', MyProfileView.as_view(), name='my-profile'),
]
