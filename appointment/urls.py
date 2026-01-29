from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),  # Nouvelle homepage
    path('home/', views.home, name='home'),  # Garder l'ancienne homepage aussi
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('create/', views.create_appointment, name='create_appointment'),
    path('list/', views.appointment_list, name='appointment_list'),
    path('edit/<int:id>/', views.edit_appointment, name='edit_appointment'),
    path('delete/<int:id>/', views.delete_appointment, name='delete_appointment'),
    path('about/', views.about, name='about'),  # ← Ajouter cette ligne
    path('detail/<int:id>/', views.appointment_detail, name='appointment_detail'),  # ← NOUVEAU
]
