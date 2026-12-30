from django.db import migrations, models
import django.db.models.deletion


SUBCATEGORIES = (
    ("workplace-professionalism", "Workplace Professionalism",
     "Professional conduct, accountability, reliability and workplace expectations.", 10),
    ("professional-skills", "Professional Skills",
     "Communication, problem solving, career and professional effectiveness.", 20),
    ("teamwork-and-collaboration", "Teamwork and Collaboration",
     "Working effectively with others, team communication and collaboration.", 30),
    ("digital-literacy", "Digital Literacy",
     "Effective, safe and informed use of workplace digital tools.", 40),
    ("responsible-use-of-ai", "Responsible Use of AI",
     "Responsible, safe and critically informed use of artificial intelligence at work.", 50),
)


def seed_subcategories(apps, schema_editor):
    Category = apps.get_model("catalog_extensions", "CatalogCategory")
    categories = Category.objects.using(schema_editor.connection.alias)
    parent = categories.get(key="workforce-development")
    for key, name, description, order in SUBCATEGORIES:
        categories.update_or_create(
            key=key,
            defaults={
                "name": name,
                "description": description,
                "display_order": order,
                "parent_id": parent.pk,
                "is_active": True,
            },
        )


class Migration(migrations.Migration):
    dependencies = [
        ("catalog_extensions", "0010_seed_workforce_development"),
    ]

    operations = [
        migrations.AddField(
            model_name="catalogcategory",
            name="parent",
            field=models.ForeignKey(
                blank=True, null=True,
                on_delete=django.db.models.deletion.PROTECT,
                related_name="children",
                to="catalog_extensions.catalogcategory",
            ),
        ),
        migrations.RunPython(seed_subcategories, migrations.RunPython.noop),
    ]
