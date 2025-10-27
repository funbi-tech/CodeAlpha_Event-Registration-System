from django.db import models

# class EventRegistration(models.Model):
#     fullname = models.CharField(max_length=100)
#     email = models.EmailField()
#     event_type = models.TextField(max_length=100, default='upcoming')
#     status = 
#     created_at = models.DateTimeField(auto_now=True)

#     def __str___(self):
#         return self.fullname

class Event(models.Model):
    STATUS_CHOICES = [
        ('upcoming', 'Upcoming'),
        ('ongoing', 'Ongoing'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=300)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    current_registrations = models.IntegerField(default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='upcoming')
    organizers = models.CharField(max_length=100, default='organized_events')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-start_date']
    
    def __str__(self):
        return self.title
    
    @property
    def is_full(self):
        return self.current_registrations >= self.capacity
    
    @property
    def available_spots(self):
        return self.capacity - self.current_registrations

class EventRegistration(models.Model):
    STATUS_CHOICES = [
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('waitlist', 'Waitlist'),
    ]
    
    fullname = models.CharField(max_length=100)
    event = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='confirmed')
    registration_date = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)
    
    class Meta:
        # unique_together = ('user', 'event')
        ordering = ['-registration_date']
    
    def __str__(self):
        return f"{self.user.username} - {self.event.title}"
    
    def save(self, *args, **kwargs):
        # Check if event is full on new registration
        if not self.pk:  # New registration
            if self.event.is_full:
                self.status = 'waitlist'
            else:
                self.event.current_registrations += 1
                self.event.save()
        super().save(*args, **kwargs)
    
    def delete(self, *args, **kwargs):
        # Decrease count when registration is deleted
        if self.status == 'confirmed':
            self.event.current_registrations -= 1
            self.event.save()
        super().delete(*args, **kwargs)


