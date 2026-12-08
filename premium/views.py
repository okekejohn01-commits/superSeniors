
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import PremiumVideo, PremiumProfile, Consultation
from .forms import SignupForm, ConsultationForm
import requests
from django.conf import settings
from django.utils import timezone

def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            PremiumProfile.objects.create(user=user, phone=form.cleaned_data['phone'])
            login(request, user)
            return redirect('premium_home')
    else:
        form = SignupForm()
    return render(request, 'premium/signup.html', {'form': form})

@login_required
def premium_home(request):
    profile, _ = PremiumProfile.objects.get_or_create(user=request.user)
    if not profile.is_premium:
        return render(request, 'premium/pay.html', {
            'paystack_public_key': settings.PAYSTACK_PUBLIC_KEY
        })
    videos = PremiumVideo.objects.all().order_by('-created_at')
    consultations = Consultation.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'premium/home.html', {'videos': videos, 'consultations': consultations})

@login_required
def consultation(request):
    if request.method == 'POST':
        form = ConsultationForm(request.POST)
        if form.is_valid():
            c = form.save(commit=False)
            c.user = request.user
            c.save()
            messages.success(request, "Sent! Admin will reply soon.")
            return redirect('premium_home')
    else:
        form = ConsultationForm()
    return render(request, 'premium/consultation.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('/')



@login_required
def pay_view(request):
    return render(request, 'premium/pay.html', {
        'paystack_public_key': settings.PAYSTACK_PUBLIC_KEY
    })



@login_required
def verify_payment(request, reference):
    url = f"https://api.paystack.co/transaction/verify/{reference}"
    headers = {"Authorization": f"Bearer {settings.PAYSTACK_SECRET_KEY}"}
    res = requests.get(url, headers=headers).json()

    if res.get('data', {}).get('status') == 'success':
        # This is the fix for your model name
        profile, created = PremiumProfile.objects.get_or_create(user=request.user)
        profile.is_premium = True
        profile.paid_on = timezone.now()
        profile.save()
        return redirect('profile')
    else:
        return render(request, 'premium/pay.html', {
            'paystack_public_key': settings.PAYSTACK_PUBLIC_KEY,
            'error': 'Payment failed, please try again'
        })


