from django.shortcuts import render, get_object_or_404, redirect
from .models import Event
from .services import RegistrationService
from django.http import HttpResponse
def hello(request):
    return HttpResponse("hello from Django in Docker")

def event_list_view(request):
    events = Event.objects.all().order_by("date")
    return render(request, "starter/event_list.html", {"events": events})


def register_view(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    error = None

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()

        if not name or not email:
            error = "Both name and email are required."
        else:
            service = RegistrationService()
            try:
                service.register_attendee_for_event(name, email, event_id)
                return redirect("starter:event_register_success", event_id=event_id)
            except ValueError as e:
                error = str(e)

    return render(request, "starter/register.html", {"event": event, "error": error})


def register_success_view(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    return render(request, "starter/register_success.html", {"event": event})