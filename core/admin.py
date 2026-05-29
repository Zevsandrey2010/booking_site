from django.contrib import admin
from .models import RoomCategory, Room, Booking


admin.site.register(RoomCategory)
admin.site.register(Room)
admin.site.register(Booking)