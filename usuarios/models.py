from django.db import models
import uuid


class Rol(models.Model):
    # Ej: Estudiante, Docente, Administrador
    nombre = models.CharField(max_length=100)
    descripcion = models.CharField(max_length=300)
    estado = models.BooleanField(default=True)
    fecha_mod = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nombre


class Usuario(models.Model):
    identificador = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=255)
    correo = models.EmailField(unique=True)
    rol = models.ForeignKey(Rol, on_delete=models.CASCADE)
    perfil_id = models.PositiveBigIntegerField(null=True, blank=True)

    def __str__(self):
        return self.username
