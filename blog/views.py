
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import PostForm
from .models import Post

def blog_list(request):
    posts = Post.objects.filter(approved=True).order_by('-created_at')
    return render(request, 'core/home.html', {'posts': posts})

@login_required
def write_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.approved = False  # waits for you to approve
            post.save()
            messages.success(request, "Your post was sent for approval! Thank you.")
            return redirect('profile')
    else:
        form = PostForm()
    return render(request, 'blog/write_post.html', {'form': form})
