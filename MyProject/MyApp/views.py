from django.shortcuts import render,redirect,get_object_or_404
from . forms import StudentForm

from .models import *
from django. http import HttpResponse
from django.contrib.auth.models import User
from.forms import*
from django.contrib.auth import authenticate,login,logout

# Create your views here.
def Home(request):
    return render(request,'MyApp/index.html')

def stdForm(request):
        if request.method =='POST':
            form=StudentForm(request.POST)
            if form.is_valid():
                form.save()
            return redirect('home')
        else:
            form = StudentForm()
            context = {'form': form}
        return render(request,'MyApp/stdform.html',context)

def registstudent(request):
    if request .method == 'POST':
        firstname = request . POST ['firstname']
        secondname = request . POST ['secondname']
        email = request . POST ['email']
        age = request . POST ['age']
        regno = request . POST ['regno']

        std = student (firstname = firstname, secondname = secondname, email = email, age = age,regno = regno )

        std . save()

        return redirect('home')

    else:
        return render (request,'MyApp/student_form.html' )


def retrievestd(request):
    std_data=student.objects.all()
    context={'std_data':std_data}
    return render(request,'MyApp/std_details.html',context)

def updatestd(request,pk):
    stud= get_object_or_404(student,pk=pk)
    if request.method=='POST':
        new_firstname= request. POST. get('firstname')
        new_secondname= request. POST.get('secondname')
        new_email= request. POST.get('email')
        new_age= request. POST.get('age')
        new_regno= request.POST.get('regno')

        stud.firstname=new_firstname
        stud.secondname=new_secondname
        stud.email=new_email
        stud.age=new_age
        stud.regno=new_regno

        stud.save()
        return redirect('fetch_std')
    else:
        context={'stud':stud}
        return render(request,'MyApp/updateStd.html',context)

def deletestd(request,pk):
    del_std=get_object_or_404(student,pk=pk)
    if request.method=='POST':
        del_std.delete()
        return redirect('fetch_std')
    else:
        return render(request,'MyApp/deletestd.html')

def userRegistration(request):
    if request.method== 'POST':
        form = customuser(request.POST)
        if form. is_valid():
            form.save()
            return redirect('login')
    else:
        form = customuser()
    context={'form':form}
    return render(request,'MyApp/regist.html',context)

def login_view(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        User=authenticate(request,username=username,password=password)
        if User is None:
            login(request,User)
            return redirect('fetch_std')
    else:
        return render(request,'MyApp/login.html')

        #log out form
def logout_view(request):
    logout(request)
    return redirect('login')                






