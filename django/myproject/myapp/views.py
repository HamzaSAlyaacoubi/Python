from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth.models import User, auth
from django.http import HttpResponse
from .models import Feature


def index(request):
    # return HttpResponse("<h1>Hello, world!</h1><p>This is the index page of myapp.</p>")
    # person = {
    #     'name': 'Alice',
    #     'age': 30,
    #     'city': 'New York'
    # }
    # return render(request, 'index.html', {'person': person})
    
    features = Feature.objects.all()
    return render(request, 'index.html', {'features': features})

def counter(request):
    text = request.POST['text']
    amount_of_words = len(text.split())
    return render(request, 'counter.html', {'amount_of_words': amount_of_words})

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username', '')
        email = request.POST.get('email', '')
        password = request.POST.get('password', '')
        password2 = request.POST.get('password2', '')

        if password == password2:
            if(User.objects.filter(email=email).exists()):
                messages.info(request, 'Email exist deja.')
                return redirect('register')
            elif(User.objects.filter(username=username).exists()):
                messages.info(request, 'Username exist deja.')
                return redirect('register')
            else:
                user = User.objects.create_user(username=username, email=email, password=password)
                # user.save()
                return redirect('login')
        else:
            messages.info(request, 'Password not matching.')
            return redirect('register')        
    else:
        return render(request, 'register.html')
    
def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        
        user = auth.authenticate(username=username, password=password)
        if user is not None:
            auth.login(request, user)
            return redirect('/')
        else:
            messages.info(request, 'Invalid credentials')
            return redirect('login')
    else:
        return render(request, 'login.html')
    
def logout(request):
    auth.logout(request)
    return redirect('index')