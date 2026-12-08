from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'category', 'body', 'image', 'video']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Give your story a title...'}),
            'body': forms.Textarea(attrs={'rows': 8, 'placeholder': 'Share your story, health tip, or experience...'}),
        }

