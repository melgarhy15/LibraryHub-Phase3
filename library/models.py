from django.conf import settings
from django.db import models


class Book(models.Model):
  title = models.CharField(max_length=200)
  author = models.CharField(max_length=150)
  isbn = models.CharField(max_length=20, unique=True)
  category = models.CharField(max_length=100, default='General')
  description = models.TextField(blank=True)
  total_copies = models.PositiveIntegerField(default=1)
  available_copies = models.PositiveIntegerField(default=1)
  added_by = models.ForeignKey(
      settings.AUTH_USER_MODEL,
      on_delete=models.SET_NULL,
      null=True,
      blank=True,
      related_name='added_books',
  )
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return f'{self.title} by {self.author}'