from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import PostCreateForm
from .models import Post

# Create your views here.
@login_required
def post_create(request):
    user = request.user

    if request.method == 'POST':
        form = PostCreateForm(request.POST, request.FILES)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.user = request.user
            instance.save()
            return redirect('profile')
    else:
        form = PostCreateForm()

    return render(request, 'post/post_create.html', {'form': form})


def feed_view(request):
    posts = Post.objects.select_related('user').all().order_by('-data_created')

    context = {
        'posts': posts
    }

    return render(request, 'post/feed.html', context)        