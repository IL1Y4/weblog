from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Post, Category, Comment


def weblog(request):
    posts = Post.objects.filter(is_published=True)
    categories = Category.objects.all()

    context = {
        'posts': posts,
        'categories': categories,
    }
    return render(request, 'weblog/blog.html', context)


def posts(request, slug):
    post = get_object_or_404(Post, slug=slug, is_published=True)
    comments = post.comments.filter(is_approved=True)

    context = {
        'post': post,
        'comments': comments,
    }
    return render(request, 'weblog/single-blog.html', context)


def add_comment(request, post_id):
    if request.method == 'POST':
        post = get_object_or_404(Post, id=post_id, is_published=True)
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        message = request.POST.get('message', '').strip()

        if name and message:
            Comment.objects.create(post=post, name=name, email=email, message=message)
            messages.success(request, 'دیدگاه شما با موفقیت ثبت شد و پس از بررسی منتشر خواهد شد')
        else:
            messages.error(request, 'لطفا نام و متن نظر را وارد کنید')
        return redirect('weblog:posts', slug=post.slug)
    return redirect('weblog:weblog')
