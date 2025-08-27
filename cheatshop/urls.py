from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

from cheats.views import register_view, profile_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('cheats.urls')),
    path('register/', register_view, name='register'),
    path('profile/', profile_view, name='profile'),
    path('login/', auth_views.LoginView.as_view(template_name='cheats/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]