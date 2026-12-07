from django.shortcuts import render
from django.utils import timezone
from .models import Post


def post_list(request):
    # Only show published posts, in date order (Django Girls dynamic data chapter).
    posts = Post.objects.filter(published_date__lte=timezone.now()).order_by('published_date')
    return render(request, 'blog/post_list.html', {'posts': posts})
