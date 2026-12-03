import os

from django.contrib.auth.hashers import make_password
from django.db import migrations

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD")


def create_admin(apps, schema_editor):
    if not ADMIN_PASSWORD:
        return
    User = apps.get_model("auth", "User")
    if not User.objects.filter(username=ADMIN_USERNAME).exists():
        User.objects.create(
            username=ADMIN_USERNAME,
            password=make_password(ADMIN_PASSWORD),
            is_staff=True,
            is_superuser=True,
        )


class Migration(migrations.Migration):
    dependencies = [
        ("chat", "0002_voice"),
        ("auth", "0012_alter_user_first_name_max_length"),
    ]
    operations = [migrations.RunPython(create_admin, migrations.RunPython.noop)]
