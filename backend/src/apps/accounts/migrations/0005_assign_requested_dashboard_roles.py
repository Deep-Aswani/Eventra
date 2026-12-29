import os

from django.db import migrations


def assign_dashboard_roles(apps, schema_editor):
    User = apps.get_model("accounts", "User")
    OrganizerProfile = apps.get_model("organizers", "OrganizerProfile")
    database = schema_editor.connection.alias

    organizer_email = os.environ.get("EVENTRA_ORGANIZER_EMAIL", "").strip()
    admin_email = os.environ.get("EVENTRA_ADMIN_EMAIL", "").strip()

    organizer = User.objects.using(database).filter(email__iexact=organizer_email).first() if organizer_email else None
    if organizer:
        User.objects.using(database).filter(pk=organizer.pk).update(role="ORGANIZER")
        organization_name = " ".join(filter(None, [organizer.first_name, organizer.last_name])) or organizer.username
        OrganizerProfile.objects.using(database).get_or_create(
            user_id=organizer.pk,
            defaults={
                "organization_name": organization_name,
                "contact_email": organizer.email,
            },
        )

    if admin_email:
        User.objects.using(database).filter(email__iexact=admin_email).update(role="ADMIN")


class Migration(migrations.Migration):
    dependencies = [
        ("accounts", "0004_user_user_email_ci_unique"),
        ("organizers", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(assign_dashboard_roles, migrations.RunPython.noop),
    ]
