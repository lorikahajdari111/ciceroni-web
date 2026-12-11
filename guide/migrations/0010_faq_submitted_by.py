from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('guide', '0009_alter_faq_id'),
    ]

    operations = [
        migrations.AlterField(
            model_name='faq',
            name='answer',
            field=models.TextField(blank=True, default='', verbose_name='Përgjigja'),
        ),
        migrations.AddField(
            model_name='faq',
            name='submitted_by',
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name='submitted_faqs',
                to=settings.AUTH_USER_MODEL,
                verbose_name='Dërguar nga',
            ),
        ),
    ]
