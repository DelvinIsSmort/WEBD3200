![alt text](image.png)

---

# **Workshop Details**

| Field              | Value                                                                    |
| ------------------ | ------------------------------------------------------------------------ |
| **Course**         | DBAS 3200 – Data-Driven Application Programming                          |
| **Instructor**     | Davis Boudreau                                                           |
| **Week**           | 7                                                                        |
| **Workshop Title** | Transaction-Safe Event Registration with Django                          |
| **Workshop Type**  | Guided Activity (Workshop)                                               |
| **Estimated Time** | 2.5–3 hours                                                              |
| **Pre-Requisites** | Workshop 06 (Dockerized Django), MP1 (ORM CRUD), models/views experience |
| **Required Tools** | Docker Desktop, VS Code, PostgreSQL, pgAdmin, Django 5, pytest-django    |
| **Focus**          | Building multi-step transactional workflows with user feedback           |

---

# **1. Overview / Purpose / Objectives**

## **Purpose**

This workshop teaches you how to implement **transaction-safe, multi-step operations** in Django using the Event Management case study. You will learn how to combine:

* Application-level business rules
* Database integrity constraints
* Django’s transactional ORM
* Locking (`select_for_update`)
* Clear user feedback and routing

This is a **major skill in enterprise back-end development**.

---

## **Objectives**

By completing this workshop, you will be able to:

* Build an event registration workflow that prevents double booking, overbooking, and partial updates.
* Use Django’s `@transaction.atomic` and `select_for_update()` for safe multi-step operations.
* Provide user-facing success and error messages.
* Create an Event List, Registration Page, and Registration Success page.
* Document your reasoning in a **project README.md** (professional practice).
* Submit required reflections in **Brightspace**.

---

# **2. Learning Outcomes Addressed**

* **Outcome 1:** Implement a Data Access Layer with an ORM
* **Outcome 4:** Manipulate data within the application
* **Outcome 5:** Exercise application-level transactional control
* **Outcome 6:** Develop professionalism in structured workflows

---

# **3. Conceptual Background (Deep Explanations)**

This section prepares you for the technical tasks.

---

## **A) Why Transactions Matter**

A **transaction** is a sequence of steps that must succeed **together**:

* Create or fetch Attendee
* Check capacity
* Create Registration
* Update the number of seats taken

If one fails, all must rollback.

This prevents real-world problems like:

* Overselling an event
* Duplicate registrations
* Incorrect seat counts
* Data corruption

---

## **B) Application-Level vs Database-Level Control**

PostgreSQL protects structural integrity (e.g., unique constraints).
But only your **application logic** knows your business rules.

Examples of business rules:

* “No registering once capacity is reached.”
* “A person may only register once per event.”
* “Seats taken must adjust correctly under concurrency.”

Django lets you encode these rules inside **services**.

---

## **C) Locking and Concurrency**

When two users register for the last seat at the same time:

* Both read “1 seat left”
* Both try to register
* Without locks → **overbooking happens**

Django’s ORM supports row-level locking:

```python
Event.objects.select_for_update().get(id=event_id)
```

This ensures:

* Only one transaction modifies the event row at a time
* The second waits until the first commits/rolls back

---

## **D) Importance of User Feedback**

Technical correctness is not enough.
Users need clear messages when:

* They register successfully
* The event is full
* They already registered
* They forget required fields

Good feedback = good user experience (UX).

---

# **4. Activity Instructions (Step-by-Step)**

These are all the steps to complete Workshop 07.

---

## **Step 0 — Start the Dockerized Django Environment**

```bash
make up
make web
```

Check:

* Django server → [http://localhost:8000](http://localhost:8000)
* pgAdmin → [http://localhost:5050](http://localhost:5050)

---

## **Step 1 — Create/Update Models for Event Management**

Create folder if missing:

```
events/
    models.py
    views.py
    urls.py
    services.py
```

### **`events/models.py`**

```python
from django.db import models

class Event(models.Model):
    title = models.CharField(max_length=200)
    date = models.DateField()
    location = models.CharField(max_length=150, blank=True, null=True)

    capacity = models.PositiveIntegerField(default=50)
    seats_taken = models.PositiveIntegerField(default=0)

    @property
    def seats_available(self):
        return self.capacity - self.seats_taken

    def __str__(self):
        return f"{self.title} ({self.date})"


class Attendee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.name} <{self.email}>"


class Registration(models.Model):
    attendee = models.ForeignKey(Attendee, on_delete=models.CASCADE, related_name="registrations")
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="registrations")
    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("attendee", "event")

    def __str__(self):
        return f"{self.attendee} registered for {self.event}"
```

Apply migrations:

```bash
make makemigrations
make migrate
```

---

## **Step 2 — Build Transactional Service Layer**

### **`events/services.py`**

```python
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
```

---

## **Step 3 — Build Views with Clear User Feedback**

### **`events/views.py`**

```python
from django.shortcuts import render, get_object_or_404, redirect
from .models import Event
from .services import RegistrationService

def event_list_view(request):
    events = Event.objects.all().order_by("date")
    return render(request, "events/event_list.html", {"events": events})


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
                return redirect("events:event_register_success", event_id=event_id)
            except ValueError as e:
                error = str(e)

    return render(request, "events/register.html", {"event": event, "error": error})


def register_success_view(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    return render(request, "events/register_success.html", {"event": event})
```

---

## **Step 4 — Create URL Routing**

### **`events/urls.py`**

```python
from django.urls import path
from . import views

app_name = "events"

urlpatterns = [
    path("", views.event_list_view, name="event_list"),
    path("<int:event_id>/register/", views.register_view, name="event_register"),
    path("<int:event_id>/register/success/", views.register_success_view, name="event_register_success"),
]
```

### **Include in `core/core/urls.py`:**

```python
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("events/", include("events.urls", namespace="events")),
]
```

---

## **Step 5 — Build Templates**

Create directory:

```
templates/
    base.html
    events/
        event_list.html
        register.html
        register_success.html
```

---

### **`templates/base.html`**

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>{% block title %}Event Management{% endblock %}</title>
</head>
<body>

<header>
    <h1>Event Management</h1>
    <nav>
        <a href="{% url 'events:event_list' %}">Event List</a>
    </nav>
    <hr>
</header>

<main>
    {% block content %}{% endblock %}
</main>

</body>
</html>
```

---

### **`templates/events/event_list.html`**

```html
{% extends "base.html" %}
{% block title %}Available Events{% endblock %}
{% block content %}
<h2>Available Events</h2>

{% for event in events %}
  <div>
    <h3>{{ event.title }}</h3>
    <p>Date: {{ event.date }}</p>
    <p>Seats taken: {{ event.seats_taken }} / {{ event.capacity }}</p>

    {% if event.seats_available > 0 %}
      <a href="{% url 'events:event_register' event.id %}">Register</a>
    {% else %}
      <p><strong>Event Full</strong></p>
    {% endif %}
  </div>
  <hr>
{% empty %}
  <p>No events found.</p>
{% endfor %}

{% endblock %}
```

---

### **`templates/events/register.html`**

```html
{% extends "base.html" %}
{% block title %}Register{% endblock %}
{% block content %}

<h2>Register for {{ event.title }}</h2>

{% if error %}
  <p style="color:red;">{{ error }}</p>
{% endif %}

<form method="POST">
  {% csrf_token %}
  <label>Name</label><br>
  <input name="name" /><br><br>

  <label>Email</label><br>
  <input name="email" type="email" /><br><br>

  <button type="submit">Submit Registration</button>
</form>

{% endblock %}
```

---

### **`templates/events/register_success.html`**

```html
{% extends "base.html" %}
{% block title %}Registration Complete{% endblock %}
{% block content %}

<h2>Registration Successful!</h2>
<p>You are registered for <strong>{{ event.title }}</strong></p>
<p><a href="{% url 'events:event_list' %}">Return to event list</a></p>

{% endblock %}
```

---

# **5. README.md Instructions (Professional Documentation)**

Students **must** create a README.md in their project root:

### **`README.md`**

```markdown
# DBAS3200 – Workshop 07 Reflection

## 1. Why is `@transaction.atomic` important?
<your answer>

## 2. How does `select_for_update()` prevent race conditions?
<your answer>

## 3. Which rules are enforced by the database vs the application?
<your answer>

## 4. How did you design user feedback for clarity?
<your answer>

## 5. How would you extend this system with payments or confirmations?
<your answer>
```

---

# **6. Brightspace Submission Instructions**

### Students must submit:

### **1. A blank file (e.g., reflections.txt)**

Content should say:

```
Reflection answers have been pasted into the Brightspace comment box.
```

### **2. Paste reflection answers into the Brightspace comments box**

This supports easy assessment and keeps student documentation in Git.

---

# **7. Deliverables Checklist**

| Deliverable             | Location                            |
| ----------------------- | ----------------------------------- |
| Django models           | `events/models.py`                  |
| Transactional service   | `events/services.py`                |
| Views & routing         | `events/views.py`, `events/urls.py` |
| Templates               | `templates/events/`                 |
| README with reflections | project root                        |
| Blank file + comments   | Brightspace submission              |

---

# **8. Reflection Questions (copy these into Brightspace comments)**

1. Explain in your own words why `@transaction.atomic` is necessary in multi-step workflows.
2. Why is `select_for_update()` required when multiple users attempt to register simultaneously?
3. Which validation requirements are enforced by the database vs your application logic?
4. How does user feedback improve the usability of your registration flow?
5. How would you extend this system to handle online payments?

---

# **9. Evaluation Criteria**

| Category                  | Description                            | Weight |
| ------------------------- | -------------------------------------- | ------ |
| **Technical Correctness** | Transactions, services, and views work | 40%    |
| **User Experience**       | Clear feedback, working routes         | 25%    |
| **Documentation**         | README reflections complete            | 20%    |
| **Professionalism**       | Git workflow, file organization        | 15%    |

---
