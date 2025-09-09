from django.db import models

# Create your models here.
"""Sample data of the model

name:eventName
dressCode
description,
startDate,
startTime,
endDate,
endTime,
category,
location: {
    address: eventData.location.address,
    longitude: eventData.location.longitude,
    latitude: eventData.location.latitude,
    }
image: eventData.image,

"""


class Event(models.Model):
    eventname = models.CharField(max_length=200)
    dressCode = models.CharField(max_length=100)
    description = models.TextField()
    startDate = models.DateField()
    startTime = models.TimeField()
    endDate = models.DateField()
    endTime = models.TimeField()
    location = models.JSONField()
    category = models.CharField(max_length=100, blank=True, null=True)
    image = models.ImageField(upload_to="event_images/")

    def __str__(self):
        return self.eventname
