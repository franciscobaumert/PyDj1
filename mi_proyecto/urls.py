from django.shortcuts import redirect
from django.urls import path, include

def redirect_to_api(request):
    return redirect('/api/')

urlpatterns = [
    path('', redirect_to_api),  # Redirige la raíz a /api/
    path('api/', include('usuarios.urls')),
]