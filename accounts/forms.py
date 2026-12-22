from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class RegisterForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(
            attrs={
                "maxlength": "254",
                "pattern": r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
                "title": "Enter a valid email address (e.g., name@example.com).",
            }
        ),
    )

    class Meta:
        model = User
        fields = ("username", "email", "first_name", "last_name")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["username"].widget.attrs.update(
            {
                "maxlength": "30",
                "pattern": r"^[A-Za-z0-9_]+$",
                "title": "Use letters, numbers, or underscores only (max 30 characters).",
            }
        )

        for field_name in ("first_name", "last_name"):
            if field_name in self.fields:
                self.fields[field_name].widget.attrs.update(
                    {
                        "maxlength": "50",
                        "pattern": r"^[A-Za-z\u0600-\u06FF\s'-]+$",
                        "title": "Enter letters only (max 50 characters).",
                    }
                )
