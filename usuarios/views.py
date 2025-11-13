from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Registro de usuario
def registrar_usuario(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        if User.objects.filter(username=username).exists():
            messages.error(request, "❌ El usuario ya existe.")
        else:
            User.objects.create_user(username=username, password=password)
            messages.success(request, "✅ Usuario registrado correctamente.")
            return redirect('login')
    return render(request, 'usuarios/registro.html')

# Login de usuario
def login_usuario(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Bienvenido, {user.username}")
            return redirect('inicio')
        else:
            messages.error(request, "❌ Credenciales incorrectas.")
    return render(request, 'usuarios/login.html')

# Cerrar sesión
def logout_usuario(request):
    logout(request)
    messages.info(request, "👋 Sesión cerrada correctamente.")
    return redirect('login')

# Vista protegida (solo usuarios logueados)
@login_required
def inicio(request):
    return render(request, 'usuarios/inicio.html')
