from rest_framework import viewsets, status
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth.hashers import check_password
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Usuario, Rol, Alumno, Curso, Asignacion
from .serializers import UsuarioSerializer, RolSerializer, LoginSerializer, AlumnoSerializer, CursoSerializer, AsignacionSerializer

class RolViewSet(viewsets.ModelViewSet):
    queryset = Rol.objects.all()
    serializer_class = RolSerializer
    permission_classes = [AllowAny]

class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer
    permission_classes = [AllowAny]

class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        correo= serializer.validated_data['correo']
        password = serializer.validated_data['password']

        try:
            usuario = Usuario.objects.select_related('rol').get(correo=correo)
        except Usuario.DoesNotExist:
            return Response(
                {'error': 'Credenciales inválidas'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        if not check_password(password, usuario.password):
            return Response(
                {'error': 'Credenciales inválidas'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        refresh = RefreshToken()
        refresh['user_id'] = usuario.id
        refresh['correo'] = usuario.correo
        refresh['rol'] = usuario.rol.nombre

        return Response({
            'access': str(refresh.access_token),
            'refresh': str(refresh),
            'correo': {
                'id': usuario.id,
                'username': usuario.username,
                'correo': usuario.correo,
                'rol': usuario.rol.nombre,
            }
        }, status=status.HTTP_200_OK)
    


class AlumnoViewSet(viewsets.ModelViewSet):
    queryset = Alumno.objects.all()
    serializer_class = AlumnoSerializer


class CursoViewSet(viewsets.ModelViewSet):
    queryset = Curso.objects.all()
    serializer_class = CursoSerializer


class AsignacionViewSet(viewsets.ModelViewSet):
    queryset = Asignacion.objects.all()
    serializer_class = AsignacionSerializer