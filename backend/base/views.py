from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Event
import json
import base64
import uuid
from django.core.files.base import ContentFile


@csrf_exempt
def create_event(request):
    if request.method == "POST":
        data = json.loads(request.body)
        try:
            # Handle image conversion
            image_file = None
            base64_image = data.get("image")
            
            if base64_image:
                # Remove the data URL prefix if present
                if base64_image.startswith('data:image'):
                    # Split on comma to get just the base64 data
                    header, base64_image = base64_image.split(',', 1)
                    # Extract file extension from header (e.g., 'data:image/jpeg;base64,' -> 'jpeg')
                    try:
                        file_ext = header.split('/')[1].split(';')[0]
                    except:
                        file_ext = 'png'  # fallback
                else:
                    file_ext = 'png'  # default extension
                
                # Decode base64
                image_data = base64.b64decode(base64_image)
                
                # Create a ContentFile with a unique name
                filename = f'event_{uuid.uuid4()}.{file_ext}'
                image_file = ContentFile(image_data, name=filename)
            
            # Create event with processed image
            event = Event.objects.create(
                eventname=data.get("name"),
                dressCode=data.get("dressCode"),
                description=data.get("description"),
                startDate=data.get("startDate"),
                startTime=data.get("startTime"),
                endDate=data.get("endDate"),
                endTime=data.get("endTime"),
                category=data.get("category"),
                location=data.get("location"),
                image=image_file,  # Pass the ContentFile instead of base64 string
            )
            
            return JsonResponse(
                {
                    "message": "Event created successfully", 
                    "event_id": event.id,
                    "image_url": event.image.url if event.image else None
                }
            )
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

def get_events(request):
    if request.method == "GET":
        events = Event.objects.all()
        events_list = []
        for event in events:
            events_list.append(
                {
                    "id": event.id,
                    "eventname": event.eventname,
                    "dressCode": event.dressCode,
                    "description": event.description,
                    "startDate": event.startDate,
                    "startTime": event.startTime,
                    "endDate": event.endDate,
                    "endTime": event.endTime,
                    "location": event.location,
                    "category": event.category,
                    "image_url": (
                        request.build_absolute_uri(event.image.url)
                        if event.image
                        else None
                    ),
                }
            )
        return JsonResponse({"events_list": events_list}, status=200)
    else:
        return JsonResponse({"error": "Invalid HTTP method"}, status=405)
