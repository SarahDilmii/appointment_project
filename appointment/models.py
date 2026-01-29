from django.db import models
from django.contrib.auth.models import User

SERVICE_CHOICES = [
    ("ADMIN", "Administration"),
    ("TEACHER", "Teacher"),
    ("SCOLARITY", "Scolarité"),
]

class Appointment(models.Model):
    STATUS_PENDING = "PENDING"
    STATUS_ACCEPTED = "ACCEPTED"
    STATUS_REJECTED = "REJECTED"

    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_ACCEPTED, "Accepted"),
        (STATUS_REJECTED, "Rejected"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="appointments")
    name = models.CharField(max_length=120)
    email = models.EmailField()
    reason = models.TextField(max_length=500)
    service = models.CharField(max_length=20, choices=SERVICE_CHOICES, default="ADMIN")
    desired_datetime = models.DateTimeField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=STATUS_PENDING)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.desired_datetime} - {self.status}"


class Notification(models.Model):
    NOTIFICATION_TYPES = [
        ('APPOINTMENT_CREATED', 'Appointment Created'),
        ('APPOINTMENT_UPDATED', 'Appointment Updated'),
        ('APPOINTMENT_ACCEPTED', 'Appointment Accepted'),
        ('APPOINTMENT_REJECTED', 'Appointment Rejected'),
        ('REMINDER', 'Reminder'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    notification_type = models.CharField(max_length=50, choices=NOTIFICATION_TYPES)
    message = models.TextField()
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, null=True, blank=True)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.get_notification_type_display()} - {self.user.username}"