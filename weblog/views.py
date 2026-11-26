from django.shortcuts import render, get_object_or_404
from .models import Post, Category

# Create your views here.
def weblog(request):
    posts = Post.objects.filter(is_published=True)
    categories = Category.objects.all()


    context = {
        'posts': posts,
        'categories': categories,
    }
    return render(request, 'weblog/blog.html')

def posts(request , slug):

    post = get_object_or_404(Post, slug=slug, is_published=True)
    comments = post.comments.filter(is_approved=True)


    context = {
        'post': post,
        'comments': comments,
}
    return render(request, 'weblog/single-blog.html')