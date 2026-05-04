from django.db import models

class Rol(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.CharField(max_length=300)
    estado = models.BooleanField(default=True)
    fecha_mod = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nombre

class Usuario(models.Model):
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=255)
    correo = models.EmailField(unique=True)
    rol = models.ForeignKey(Rol, on_delete=models.CASCADE)

    def __str__(self):
        return self.username


class Alumno(models.Model):
    Nombre = models.CharField(max_length=100)
    Apellido = models.CharField(max_length=100)
    Edad = models.IntegerField()
    Genero = models.CharField(max_length=25)
    Correo = models.EmailField()
    Telefono = models.CharField(max_length=15)
    FechaMod = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.Nombre


class Curso(models.Model):
    Nombre = models.CharField(max_length=100)
    Descripcion = models.CharField(max_length=300)
    FechaMod = models.DateTimeField(auto_now=True)
    Activo = models.BooleanField(default=True)

    def __str__(self):
        return self.Nombre


class Asignacion(models.Model):
    Comentarios = models.CharField(max_length=300)
    FechaMod = models.DateTimeField(auto_now=True)
    Activo = models.BooleanField(default=True)
    Alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE)
    Curso = models.ForeignKey(Curso, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.Alumno} - {self.Curso}"