from django.core.management.base import BaseCommand

from apps.ticketing.services import release_expired_reservations


class Command(BaseCommand):
    help = "Release expired ticket inventory holds and expire their bookings."

    def handle(self, *args, **options):
        count = release_expired_reservations()
        self.stdout.write(self.style.SUCCESS(f"Expired {count} booking(s)."))
