from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.decorators import api_view, permission_classes #trae datos del usuario
from rest_framework.response import Response
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAuthenticatedOrReadOnly
from .models import Cliente
from .serializers import ClienteSerializer
from .models import Proyectos
from .serializers import ProyectosSerializer
from .models import Servicios
from .serializers import ServiciosSerializer
from .models import Cotizacion
from .serializers import CotizacionSerializer
from .models import CotizacionItem
from .serializers import CotizacionItemSerializer
from .models import UserProfile
from .serializers import UserProfileSerializer



from django.http import HttpResponse
from django.template.loader import render_to_string
from io import BytesIO
from xhtml2pdf import pisa




@api_view(['GET'])
@permission_classes([AllowAny])
def my_profile(request):
    if not request.user.is_authenticated:
        return Response({
            "authenticated": False,
            "detail": "Inicia sesión o envía Authorization: Bearer <token>"
        }, status=200)
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    serializer = UserProfileSerializer(profile)
    return Response({"authenticated": True, "profile": serializer.data})



class MyProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        profile, created = UserProfile.objects.get_or_create(user=request.user)
        serializer = UserProfileSerializer(profile, context={'request': request})
        return Response(serializer.data)

    def put(self, request):
        profile, created = UserProfile.objects.get_or_create(user=request.user)
        serializer = UserProfileSerializer(profile, data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request):
        profile, created = UserProfile.objects.get_or_create(user=request.user)
        serializer = UserProfileSerializer(profile, data=request.data, partial=True, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    permission_classes = [AllowAny]


class ProyectosViewSet(viewsets.ModelViewSet):
    queryset = Proyectos.objects.all()
    serializer_class = ProyectosSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]



class ServiciosViewSet(viewsets.ModelViewSet):
    queryset = Servicios.objects.all()
    serializer_class = ServiciosSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class CotizacionViewSet(viewsets.ModelViewSet):
    queryset = Cotizacion.objects.all().order_by('-creado')
    serializer_class = CotizacionSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class CotizacionItemViewSet(viewsets.ModelViewSet):
    queryset = CotizacionItem.objects.all()
    serializer_class = CotizacionItemSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]



def cotizacion_pdf(request, pk):
    cotizacion = Cotizacion.objects.get(pk=pk)
    items = CotizacionItem.objects.filter(cotizacion=cotizacion)

    html = render_to_string("pdf/cotizacion.html", {
        "cotizacion": cotizacion,
        "items": items
    })

    result = BytesIO()
    pisa.CreatePDF(html, dest=result)

    response = HttpResponse(result.getvalue(), content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="cotizacion_{pk}.pdf"'
    return response
