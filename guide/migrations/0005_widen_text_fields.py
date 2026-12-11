from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('guide', '0004_convert_category'),
    ]

    operations = [
        migrations.AlterField(
            model_name='landmark',
            name='category',
            field=models.CharField(max_length=150),
        ),
        migrations.AlterField(
            model_name='landmark',
            name='description_short',
            field=models.CharField(blank=True, max_length=500),
        ),
        migrations.AlterField(
            model_name='landmark',
            name='importance',
            field=models.CharField(blank=True, max_length=500),
        ),
        migrations.AlterField(
            model_name='landmark',
            name='location',
            field=models.CharField(max_length=500),
        ),
        migrations.AlterField(
            model_name='landmark',
            name='hours',
            field=models.CharField(blank=True, max_length=500),
        ),
        migrations.AlterField(
            model_name='landmark',
            name='search_query',
            field=models.CharField(blank=True, max_length=500),
        ),
        migrations.AlterField(
            model_name='landmark',
            name='keywords',
            field=models.CharField(blank=True, max_length=1000),
        ),
    ]
