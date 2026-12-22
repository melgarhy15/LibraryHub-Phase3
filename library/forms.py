from django import forms
from django.core.validators import MinLengthValidator

from .models import Book


class BookForm(forms.ModelForm):
    """Add/Edit form. status, borrowed_by and borrow_date are deliberately not here."""

    title = forms.CharField(
        min_length=2,
        max_length=100,
        widget=forms.TextInput(attrs={'placeholder': 'Enter book title'}),
    )
    author = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'placeholder': "Enter author's name",
            'pattern': r'(?=.*[A-Za-z])[A-Za-z .\-]+',
            'title': 'Letters, spaces, dots and hyphens only.',
            'minlength': 3,  # the model also enforces this on the server
        }),
    )
    isbn = forms.CharField(
        label='Book ID / ISBN',
        max_length=20,
        widget=forms.TextInput(attrs={
            'placeholder': 'e.g. BK-1054',
            'pattern': r'[A-Za-z0-9\-]+',
            'title': 'Letters, digits and hyphens only.',
        }),
        validators=[],
    )
    category = forms.ChoiceField(
        choices=[('', 'Select a category')] + Book.CATEGORY_CHOICES,
    )
    description = forms.CharField(
        max_length=500,
        validators=[MinLengthValidator(20)],
        widget=forms.Textarea(attrs={
            'placeholder': 'Enter book description',
            'minlength': 20,
        }),
    )

    class Meta:
        model = Book
        fields = ['isbn', 'title', 'author', 'category', 'description']

    def clean_isbn(self):
        isbn = self.cleaned_data['isbn']
        if not all(c.isascii() and (c.isalnum() or c == '-') for c in isbn):
            raise forms.ValidationError('Use letters, digits and hyphens only.')
        others = Book.objects.filter(isbn__iexact=isbn).exclude(pk=self.instance.pk)
        if others.exists():
            raise forms.ValidationError('This Book ID already exists.')
        return isbn
