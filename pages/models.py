from django.db import models


class Inquiry(models.Model):
    """A booking or partnership enquiry submitted through the contact form."""

    class EventType(models.TextChoices):
        BRAND = "brand", "Brand campaign"
        EVENT = "event", "Event or hosting"
        MEDIA = "media", "Media or press"
        ROSTER = "roster", "Joining the roster"
        OTHER = "other", "Something else"

    name = models.CharField(max_length=120)
    email = models.EmailField()
    company = models.CharField(max_length=120, blank=True)
    phone = models.CharField(max_length=40, blank=True)
    event_type = models.CharField(max_length=20, choices=EventType.choices, default=EventType.BRAND)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    handled = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "inquiries"

    def __str__(self) -> str:
        return f"{self.name} <{self.email}> ({self.get_event_type_display()})"
