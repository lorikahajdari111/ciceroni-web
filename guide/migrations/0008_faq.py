from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("guide", "0007_contactmessage"),
    ]

    operations = [
        migrations.CreateModel(
            name="FAQ",
            fields=[
                ("id", models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("question", models.CharField(max_length=500, verbose_name="Pyetja")),
                ("answer", models.TextField(verbose_name="Përgjigja")),
                ("order", models.PositiveIntegerField(default=0, help_text="Numri më i vogël shfaqet i pari.", verbose_name="Rendi i shfaqjes")),
                ("is_published", models.BooleanField(default=True, verbose_name="Publikuar")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={
                "verbose_name": "FAQ",
                "verbose_name_plural": "FAQs",
                "ordering": ["order", "created_at"],
            },
        ),
    ]
