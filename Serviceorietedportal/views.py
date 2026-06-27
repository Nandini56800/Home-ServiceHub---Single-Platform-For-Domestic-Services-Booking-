from django.http import request
from django.shortcuts import render,redirect
#from django.contrib.auth.models import authenticate, login,logout
from django.http import HttpResponse
from Service.models import *

def welcome(request):
    return render(request,"welcome.html")
def about(request):
    return render(request,"about.html")
def login(request):
    if request.method=='POST':
        usname=request.POST.get('username')
        passd=request.POST.get('password')
        #user=authenticate(request,username=usname,password=passd)
        user=assignworkersdetails.objects.filter(workersname=usname,workerscontactnumber=passd).count()
        if user > 0:
            #login (request,user)
            user=assignworkersdetails.objects.filter(workersname=usname,workerscontactnumber=passd).first()
            request.session['workersession']=True
            request.session['workername']=usname
            request.session['w_id']=user.id
            return redirect("/service/adminhome/")
        else:
            return HttpResponse('Invalid Username And Password!!! ') 
    return render(request,"login.html")

def wlogoutPage(request):
    del request.session['workersession']
    return redirect('/')
def home(request):
    return render(request,"homepage/home.html")

def ulogin(request):
    if request.method=='POST':
        usname=request.POST.get('username')
        passd=request.POST.get('password')
        #user=authenticate(request,username=usname,password=passd)
        user=userdetails.objects.filter(userfullname=usname,password=passd).count()
        if user > 0:
            #login (request,user)
            user=userdetails.objects.filter(userfullname=usname,password=passd).first()
            request.session['usersession']=True
            request.session['userrname']=usname
            request.session['u_id']=user.id
            return redirect("/service/userhome/")
        else:
            message="Invalid Username And Password!!!"
            return render(request,"userlogin.html",{"message":message})
    return render(request,"userlogin.html")



def ulogoutPage(request):
    del request.session['usersession']
    return redirect('/')

