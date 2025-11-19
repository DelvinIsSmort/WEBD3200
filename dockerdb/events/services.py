from django.db import transaction, IntegrityError
from .models import Event, Attendee, Registration

class RegistrationService:
    @transaction.atomic
    def register_attendee_for_event(self, name, email, event_id):
        """
        Safe registration workflow:
        1. Fetch or create attendee.
        2. Lock the event row to prevent race conditions.
        3. Check seat availability.
        4. Create registration.
        5. Update seats_taken.
        Rolls back automatically if anything fails.       
        """

        attendee, _ = Attendee.objects.get_or_create(
            email=email,
            defaults={"name": name}
        )

        event = Event.objects.select_for_update().get(id=event_id)

        if event.seats_available <= 0:
            raise ValueError("Event is full. No seats available.")

        try:
            Registration.objects.create(attendee=attendee, event=event)
        except IntegrityError:
            raise ValueError("You are already registered for this event.")

        event.seats_taken += 1
        event.save()

        return {"attendee": attendee.name, "event": event.title}