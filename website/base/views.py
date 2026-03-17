from django.shortcuts import render,HttpResponse,redirect
from base.models import Categories,Articles
from base.form import RegistrationFrom
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import auth
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required(login_url='login')
def home (request):
    context={
        'categories':Categories.objects.all().order_by('created_at'),
        # 'articles':Articles.objects.all().filter(status='is treanding')
        # 'articles': Articles.objects.all()
        'articles': Articles.objects.filter(is_trending=True),
        'articles_not_trending': Articles.objects.filter(status='Published', is_trending=False).order_by('updated_at'),


    }
    return render (request,'home.html',context)


def post(request,cname):
    category=Categories.objects.get(category=cname)
    context={
        'category': cname,
        'articles': Articles.objects.all().filter(status='Published',category=category.id)
    }
    return render (request,'post.html',context)

def article(request, category,  slug,):
    category=Categories.objects.get(category=category)

    context={
        
        'article':Articles.objects.get(category=category,slug=slug)
    }
    return render(request,"article.html",context)


@login_required(login_url='login')
def single_article(request,slug):
    context={
        "article":Articles.objects.get(slug=slug)
    }
    return render(request,'article.html',context)


def register(request):
    if request.method=='POST':
        form=RegistrationFrom(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form=RegistrationFrom()
   

    context={
        'form':form
    }
    return render(request,'register.html',context)

def user_login(request):
    if request.method=='POST':
        form=AuthenticationForm(request,request.POST)
        if form.is_valid():
            username=form.cleaned_data['username']
            password=form.cleaned_data['password']
            user=auth.authenticate(username=username,password=password)
            if user is not None:
                auth.login(request,user)
                return redirect('home')
    else:
        form=AuthenticationForm()
    context={
        'form':form
    
    }
    return render(request,'login.html',context)


def user_logout(request):
    auth.logout(request)
    return redirect('home')





