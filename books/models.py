from django.db import models
from django.contrib.auth.models import User

class Book(models.Model):
    STATUS_CHOICES = [
        ('want', 'Want to Read'),
        ('reading', 'Currently Reading'),
        ('finished', 'Finished'),
    ]

    GENRE_CHOICES = [
        ('technology', 'Technology'),
        ('fiction', 'Fiction'),
        ('self_help', 'Self Help'),
        ('science', 'Science'),
        ('history', 'History'),
        ('other', 'Other'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    genre = models.CharField(max_length=50, choices=GENRE_CHOICES, default='other')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='want')
    rating = models.IntegerField(default=0)
    description = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    cover_image = models.ImageField(upload_to='covers/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title