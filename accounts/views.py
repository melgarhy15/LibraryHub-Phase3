from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from .forms import RegisterForm
from django.contrib.auth import get_user_model
from django.http import JsonResponse
from django.views.decorators.http import require_GET
def register_view(request):
    if request.user.is_authenticated:
        return redirect('/')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'تم إنشاء الحساب وتسجيل الدخول بنجاح!')
            return redirect('/')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('/')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'أهلاً بيك يا {user.username}!')
            return redirect('/')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, 'تم تسجيل الخروج بنجاح.')
    return redirect('/accounts/login/')
    User = get_user_model()


@require_GET
def check_availability(request):
    field = request.GET.get("field", "").strip().lower()
    value = request.GET.get("value", "").strip()

    if not value:
        return JsonResponse({"taken": False})

    if field == "username":
        taken = User.objects.filter(username__iexact=value).exists()
    elif field == "email":
        taken = User.objects.filter(email__iexact=value).exists()
    else:
        return JsonResponse({"taken": False}, status=400)

    return JsonResponse({"taken": taken})
