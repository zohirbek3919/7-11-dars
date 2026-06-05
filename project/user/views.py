from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import RegisterForm


def register_view(request):
    if request.user.is_authenticated:
        return redirect('kino_list')

    if request.method == 'POST':
        form = RegisterForm(data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Ro'yxatdan muvaffaqiyatli o'tdingiz! Endi tizimga kiring.")
            return redirect('login')
        else:
            messages.error(request, "Ma'lumotlarni to'g'ri kiriting.")
    else:
        form = RegisterForm()

    return render(request, 'user/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('kino_list')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Xush kelibsiz, {user.username}!")
            next_url = request.POST.get('next') or request.GET.get('next') or 'kino_list'
            return redirect(next_url)
        else:
            messages.error(request, "Username yoki parol noto'g'ri.")

    return render(request, 'user/login.html', {'next': request.GET.get('next', '')})


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.info(request, "Tizimdan chiqdingiz.")
    return redirect('kino_list')