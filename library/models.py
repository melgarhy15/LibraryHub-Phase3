
from django.conf import settings
from django.db import models
from django.core.validators import RegexValidator, MinLengthValidator


class Book(models.Model):

    CATEGORY_CHOICES = [
        ('programming', 'Programming'),
        ('networking', 'Networking'),
        ('security', 'Cybersecurity'),
        ('database', 'Database'),
        ('fiction', 'Fiction'),
        ('science', 'Science'),
    ]

    STATUS_CHOICES = [
        ('Available', 'Available'),
        ('Borrowed', 'Borrowed'),
    ]

    author_validator = RegexValidator(
    regex=r'^(?=.*[A-Za-z])[A-Za-z .-]+$',
    message='Author name can contain only letters, spaces, dots, and hyphens.'
    ) 

    title = models.CharField(max_length=200)

    author = models.CharField(
        max_length=150,
        validators=[
            MinLengthValidator(3),
            author_validator,
        ]
    )

    isbn = models.CharField(max_length=20, unique=True)

    category = models.CharField(
        max_length=100,
        choices=CATEGORY_CHOICES,
        default='programming'
    )

    description = models.TextField(
    max_length=500,
    blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Available'
    )

    borrowed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='borrowed_books'
    )

    borrow_date = models.DateTimeField(
        null=True,
        blank=True
    )

    total_copies = models.PositiveIntegerField(default=1)

    available_copies = models.PositiveIntegerField(default=1)

    added_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='added_books'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.title} by {self.author}'
