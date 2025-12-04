from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0003_servicios'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='servicios',
            name='proyecto',
        ),
        migrations.RemoveField(
            model_name='servicios',
            name='price',
        ),
        migrations.AddField(
            model_name='proyectos',
            name='servicio',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.servicios', null=True, blank=True),
        ),
    ]
