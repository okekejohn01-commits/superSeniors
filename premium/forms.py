from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Consultation

class SignupForm(UserCreationForm):
    phone = forms.CharField(max_length=20, required=False)
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ['username', 'email', 'phone', 'password1', 'password2']

class ConsultationForm(forms.ModelForm):
    class Meta:
        model = Consultation
        fields = ['message']
        widgets = {'message': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Describe your health concern...'})}