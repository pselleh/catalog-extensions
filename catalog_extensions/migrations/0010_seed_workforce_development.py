from django.db import migrations


def seed_workforce_development(apps, schema_editor):
    CatalogCategory = apps.get_model("catalog_extensions", "CatalogCategory")
    CatalogCategory.objects.using(schema_editor.connection.alias).update_or_create(
        key="workforce-development",
        defaults={
            "name": "Workforce Development",
            "description": (
                "Foundational workplace professionalism, professional skills, "
                "teamwork and collaboration, digital literacy, and responsible AI."
            ),
            "display_order": 110,
            "is_active": True,
        },
    )


class Migration(migrations.Migration):
    dependencies = [
        ("catalog_extensions", "0009_program_credit_approval_permission"),
    ]

    # Do not delete categories or their course/program relationships on rollback.
    operations = [
        migrations.RunPython(seed_workforce_development, migrations.RunPython.noop),
    ]
