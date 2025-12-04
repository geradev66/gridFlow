from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0004_update_models'),
    ]

    operations = [
        migrations.AlterField(
            model_name='proyectos',
            name='servicio',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='core.servicios', null=True, blank=True),
        ),
    ]

