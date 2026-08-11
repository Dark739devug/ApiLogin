from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from .models import Usuario, Rol


class RolSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rol
        fields = '__all__'


class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = '__all__'
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        validated_data['password'] = make_password(validated_data['password'])
        return super().create(validated_data)

    def validate(self, attrs):
        rol = attrs.get('rol') or getattr(self.instance, 'rol', None)
        perfil_id = attrs.get('perfil_id', getattr(self.instance, 'perfil_id', None))
        roles_academicos = {'alumno', 'estudiante', 'catedrático', 'catedratico', 'docente'}
        if rol and rol.nombre.casefold() in roles_academicos and not perfil_id:
            raise serializers.ValidationError({'perfil_id': 'El perfil académico es obligatorio para este rol.'})
        return attrs

    def update(self, instance, validated_data):
        if 'password' in validated_data:
            validated_data['password'] = make_password(validated_data['password'])
        return super().update(instance, validated_data)


class LoginSerializer(serializers.Serializer):
    correo = serializers.CharField()
    password = serializers.CharField(write_only=True)
