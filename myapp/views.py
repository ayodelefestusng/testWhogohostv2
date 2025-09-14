from django.shortcuts import render, redirect
from .models import Post
from .forms import PostForm

def home(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PostForm()

    posts = Post.objects.all()
    return render(request, 'myapp/home.html', {'form': form, 'posts': posts})