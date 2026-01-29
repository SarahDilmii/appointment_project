from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User

from .models import Appointment
from .forms import AppointmentForm
from django.core.paginator import Paginator
from django.utils import timezone
from django.db.models import Count, Q
from datetime import timedelta


def home(request):
    if request.user.is_authenticated:
        # Statistiques réelles
        from django.utils import timezone
        from datetime import datetime, timedelta

        today = timezone.now().date()

        context = {
            'today_count': Appointment.objects.filter(
                user=request.user,
                desired_datetime__date=today
            ).count(),

            'pending_count': Appointment.objects.filter(
                user=request.user,
                status='PENDING'
            ).count(),

            'completed_count': Appointment.objects.filter(
                user=request.user,
                status='ACCEPTED'
            ).count(),

            'total_count': Appointment.objects.filter(
                user=request.user
            ).count(),
        }
        return render(request, "appointment/home.html", context)

    return render(request, "appointment/home.html")


def login_view(request):
    """Handle user login"""
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect("appointment_list")
        else:
            messages.error(request, "❌ Invalid username or password.")
            return render(request, "appointment/login.html")
    
    return render(request, "appointment/login.html")


def register_view(request):
    """Handle user registration"""
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        password_confirm = request.POST.get("password_confirm")
        
        if password != password_confirm:
            messages.error(request, "❌ Passwords do not match.")
            return render(request, "appointment/register.html")
        
        if User.objects.filter(username=username).exists():
            messages.error(request, "❌ Username already exists.")
            return render(request, "appointment/register.html")
        
        if User.objects.filter(email=email).exists():
            messages.error(request, "❌ Email already exists.")
            return render(request, "appointment/register.html")
        
        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        messages.success(request, "✅ Account created successfully!")
        return redirect("appointment_list")
    
    return render(request, "appointment/register.html")

# Dans views.py, modifiez appointment_list
@login_required
def appointment_list(request):
    q = request.GET.get("q", "").strip()

    qs = Appointment.objects.filter(user=request.user)
    if q:
        qs = qs.filter(reason__icontains=q) | qs.filter(name__icontains=q) | qs.filter(email__icontains=q)

    # Calculer les statistiques AVANT la pagination
    now = timezone.now()

    # Statistiques sur TOUS les rendez-vous, pas juste la page
    all_appointments = Appointment.objects.filter(user=request.user)
    if q:
        all_appointments = all_appointments.filter(reason__icontains=q) | all_appointments.filter(
            name__icontains=q) | all_appointments.filter(email__icontains=q)

    total_count = all_appointments.count()
    pending_count = all_appointments.filter(status='PENDING').count()
    accepted_count = all_appointments.filter(status='ACCEPTED').count()
    today_count = all_appointments.filter(
        desired_datetime__date=now.date()
    ).count()

    # Pagination
    paginator = Paginator(qs.order_by("-created_at"), 10)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "page_obj": page_obj,
        "q": q,
        "now": now,
        "total_count": total_count,
        "pending_count": pending_count,
        "accepted_count": accepted_count,
        "today_count": today_count,
    }

    return render(request, "appointment/list.html", context)

@login_required
def create_appointment(request):
    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appt = form.save(commit=False)
            appt.user = request.user
            appt.save()
            messages.success(request, "✅ Votre demande de rendez-vous a été envoyée avec succès.")
            return redirect("appointment_list")
        else:
            messages.error(request, "❌ Veuillez corriger les erreurs du formulaire.")
    else:
        form = AppointmentForm()

    return render(request, "appointment/create.html", {"form": form})


@login_required
def edit_appointment(request, id):
    appointment = get_object_or_404(Appointment, id=id, user=request.user)
    
    if request.method == "POST":
        form = AppointmentForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Votre rendez-vous a été mis à jour avec succès.")
            return redirect("appointment_list")
        else:
            messages.error(request, "❌ Veuillez corriger les erreurs du formulaire.")
    else:
        form = AppointmentForm(instance=appointment)
    
    return render(request, "appointment/edit.html", {"form": form, "appointment": appointment})


@login_required
def delete_appointment(request, id):
    appointment = get_object_or_404(Appointment, id=id, user=request.user)
    
    if request.method == "POST":
        appointment.delete()
        messages.success(request, "✅ Votre rendez-vous a été supprimé avec succès.")
        return redirect("appointment_list")
    
    return render(request, "appointment/delete.html", {"appointment": appointment})


from datetime import timedelta
from django.utils import timezone


@login_required
def dashboard(request):
    now = timezone.now()
    user_appointments = Appointment.objects.filter(user=request.user)

    # Statistiques
    total_count = user_appointments.count()
    pending_count = user_appointments.filter(status='PENDING').count()
    accepted_count = user_appointments.filter(status='ACCEPTED').count()
    rejected_count = user_appointments.filter(status='REJECTED').count()

    # Appointments d'aujourd'hui
    today_appointments = user_appointments.filter(
        desired_datetime__date=now.date()
    ).order_by('desired_datetime')[:5]

    # Appointments de la semaine
    next_week = now + timedelta(days=7)
    upcoming_appointments = user_appointments.filter(
        desired_datetime__range=[now, next_week]
    ).order_by('desired_datetime')[:6]

    # Activity récente (simplifié - dans une vraie app, vous auriez un modèle Activity)
    recent_activity = []
    recent_appointments = user_appointments.order_by('-created_at')[:5]
    for appt in recent_appointments:
        recent_activity.append({
            'type': 'created',
            'message': f'Appointment scheduled with {appt.name}',
            'time': appt.created_at
        })

    context = {
        'total_count': total_count,
        'pending_count': pending_count,
        'accepted_count': accepted_count,
        'rejected_count': rejected_count,
        'today_appointments': today_appointments,
        'upcoming_appointments': upcoming_appointments,
        'recent_activity': recent_activity,
    }

    return render(request, 'appointment/dashboard.html', context)


def old_home(request):
    """Ancienne page d'accueil simple"""
    return render(request, "appointment/home.html")
def dashboard(request):
    """Nouveau dashboard avec statistiques"""
    if not request.user.is_authenticated:
        return redirect('login')

    now = timezone.now()
    user_appointments = Appointment.objects.filter(user=request.user)

    # Statistiques
    total_count = user_appointments.count()
    pending_count = user_appointments.filter(status='PENDING').count()
    accepted_count = user_appointments.filter(status='ACCEPTED').count()
    rejected_count = user_appointments.filter(status='REJECTED').count()

    # Appointments d'aujourd'hui
    today_appointments = user_appointments.filter(
        desired_datetime__date=now.date()
    ).order_by('desired_datetime')[:5]

    # Appointments de la semaine
    from datetime import timedelta
    next_week = now + timedelta(days=7)
    upcoming_appointments = user_appointments.filter(
        desired_datetime__range=[now, next_week]
    ).exclude(desired_datetime__date=now.date()).order_by('desired_datetime')[:6]

    context = {
        'total_count': total_count,
        'pending_count': pending_count,
        'accepted_count': accepted_count,
        'rejected_count': rejected_count,
        'today_appointments': today_appointments,
        'upcoming_appointments': upcoming_appointments,
    }

    return render(request, 'appointment/dashboard.html', context)

def about(request):
    return render(request, 'appointment/about.html')


@login_required
def appointment_detail(request, id):
    """Page de détails d'un rendez-vous"""
    appointment = get_object_or_404(Appointment, id=id, user=request.user)

    # Calculer le temps restant
    from django.utils import timezone
    now = timezone.now()
    time_until = appointment.desired_datetime - now

    context = {
        'appointment': appointment,
        'time_until': time_until,
        'is_past': appointment.desired_datetime < now,
        'is_today': appointment.desired_datetime.date() == now.date(),
    }

    return render(request, 'appointment/detail.html', context)