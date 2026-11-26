from django.shortcuts import render
from .models import Profile, Skill, Experience
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContactMessage
#صفحه خانه
def home(request):
    profile = Profile.objects.first()
    skills = Skill.objects.all()
    experiences = Experience.objects.all()

    context = {
        'profile': profile,
        'skills': skills,
        'experiences': experiences,
    }
    return render(request, 'myweb/index.html')

#صفحه درباره ما
def about(request):
    return render(request, 'myweb/about-us.html')


def services(request):
    return render(request, 'myweb/services.html')


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()


        if name and email and message:
            ContactMessage.objects.create(name=name, email=email, subject=subject, message=message)
            messages.success(request, 'پیام شما با موفقیت در دیتابیس ثبت گردید ')
            return redirect('Myweb:contact')
        else:
            messages.error(request, 'لطفا تمامی فیلد های الزامی رو پر کنید')
            
    return render(request, 'Myweb/contact.html')



def blog(request):
    return render(request, 'myweb/blog.html')


