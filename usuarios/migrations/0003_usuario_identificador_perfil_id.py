import uuid
from django.db import migrations, models


def asignar_identificadores(apps, schema_editor):
    Usuario = apps.get_model('usuarios', 'Usuario')
    for usuario in Usuario.objects.filter(identificador__isnull=True).iterator():
        usuario.identificador = uuid.uuid4()
        usuario.save(update_fields=['identificador'])


class Migration(migrations.Migration):
    dependencies = [('usuarios', '0002_delete_alumno_curso_asignacion')]
    operations = [
        migrations.AddField(
            model_name='usuario', name='identificador',
            field=models.UUIDField(blank=True, editable=False, null=True),
        ),
        migrations.RunPython(asignar_identificadores, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='usuario', name='identificador',
            field=models.UUIDField(default=uuid.uuid4, editable=False, unique=True),
        ),
        migrations.AddField(
            model_name='usuario', name='perfil_id',
            field=models.PositiveBigIntegerField(blank=True, null=True),
        ),
    ]
