from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from blog.models import Post, Advert
from premium.models import PremiumVideo

def home(request):
    posts = Post.objects.filter(approved=True).order_by('-created_at')[:6]
    adverts = Advert.objects.filter(is_active=True)[:3]
    teaser = PremiumVideo.objects.all().order_by('-created_at')[:1]
    is_premium = request.user.groups.filter(name='Premium Member').exists() if request.user.is_authenticated else False
    return render(request, 'core/home.html', {
        'posts': posts,
        'adverts': adverts,
        'teaser': teaser,
        'is_premium': is_premium
    })


@login_required
def profile(request):
    my_posts = Post.objects.filter(author=request.user).order_by('-created_at')
    return render(request, 'core/profile.html', {'my_posts': my_posts})