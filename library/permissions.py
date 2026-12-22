from functools import wraps

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


def admin_required(view):
    """Guests go to the login page; logged-in non-admins get a 403."""
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if request.user.role != 'admin':
            raise PermissionDenied
        return view(request, *args, **kwargs)
    return login_required(wrapper)
