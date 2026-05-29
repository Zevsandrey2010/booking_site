from django.db import models


class RoomCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name = "Категорія кімнати"
        verbose_name_plural = "Категорії кімнат"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Room(models.Model):
    number = models.IntegerField(unique=True)
    category = models.ForeignKey(
        RoomCategory,
        on_delete=models.CASCADE,
        related_name="rooms"
    )
    price_per_night = models.DecimalField(max_digits=8, decimal_places=2)
    is_available = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Кімната"
        verbose_name_plural = "Кімнати"
        ordering = ["number"]

    def __str__(self):
        return f"Room {self.number}"


class Booking(models.Model):
    guest_name = models.CharField(max_length=100)
    room = models.ForeignKey(
        Room,
        on_delete=models.CASCADE,
        related_name="bookings"
    )
    check_in = models.DateField()
    check_out = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Бронювання"
        verbose_name_plural = "Бронювання"
        ordering = ["-created_at"]
#wewmr
    def __str__(self):
        return f"{self.guest_name} - Room {self.room.number}"