
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .models import Event, Registration
import json


def event_list(request):
    events = Event.objects.all()
    data = []

    for event in events:
        data.append({
            "id": event.id,
            "title": event.title,
            "description": event.description,
            "date": event.date,
            "location": event.location
        })

    return JsonResponse(data, safe=False)


@csrf_exempt
def register_event(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)

            event = Event.objects.get(id=data['event_id'])

            registration = Registration.objects.create(
                event=event,
                name=data['name'],
                email=data['email']
            )

            return JsonResponse({
                "message": "Registration successful",
                "registration_id": registration.id
            })

        except Event.DoesNotExist:
            return JsonResponse({
                "error": "Event not found. Please enter a valid Event ID."
            }, status=404)

        except (KeyError, ValueError, json.JSONDecodeError):
            return JsonResponse({
                "error": "Invalid registration details."
            }, status=400)

    return JsonResponse({"error": "POST method required"}, status=405)


def home(request):
    return render(request, 'index.html')
