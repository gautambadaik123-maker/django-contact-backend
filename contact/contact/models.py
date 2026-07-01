from django.db import models

class ContactMessage(models.Model):
    # The basic information needed for a contact form
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    
    # Automatically saves the exact time the message was sent
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name}"
