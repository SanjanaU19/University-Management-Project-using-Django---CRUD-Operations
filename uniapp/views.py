from django.shortcuts import render,redirect
from .models import University
from django.db import connection
from django.contrib.auth import logout

# Create your views here.

def Uni1(request):
    return render(request,'createuniversity.html')

def Universe1(request):
    uid = request.POST['university_id']
    uname = request.POST['name']
    foundation_year = request.POST['foundation_year']
    email = request.POST['email']
    city = request.POST['city']
    mobile_no = request.POST['contact']
    state = request.POST['state']
    website = request.POST['website']
    address = request.POST['address']


    University.objects.create(
        uid = uid,
        uname = uname,
        foundation_year=foundation_year,
        email = email,
        city = city,
        mobile_no = mobile_no,
        state = state,
        website = website,
        address = address
    )

    return render(request,'createuniversity.html',{"msg":"Data Successfully Added!!!!"})

def Showall(request):
    s1 = University.objects.all()
    return render(request,'showalluniversity.html',{'unidb':s1})

def Searchuniversity(request):
    if request.method =="GET":
        uid = request.GET['uid']
        s1 = University.objects.filter(uid=uid)

        return render(request,'showalluniversity.html',{'unidb':s1})

def GetUpdateUniversity(request,uid):
    unidata = University.objects.get(uid=uid)
    return render(request,'updateuniversity.html',{'unidata':unidata})

def updateUniversity(request,uid):
    if request.method == "POST":
        unidata = University.objects.get(uid=uid)

        unidata.uname = request.POST['uname']
        unidata.foundation_year = request.POST['foundation_year']
        unidata.email = request.POST['email']
        unidata.mobile_no = request.POST['mobile_no']
        unidata.website = request.POST['website']
        unidata.address = request.POST['address']
        unidata.city = request.POST['city']
        unidata.state = request.POST['state']

        unidata.save()

        return redirect('showall')

def DeleteUniversity(request, uid):
    if request.method == "POST":
        unidata = University.objects.get(uid=uid)
        unidata.delete()

    return redirect('showall')

def Home(request):
    return render(request, 'home.html')

def LoginPage(request):
    return render(request,'login.html')

def login1(request):
    return redirect('home')


def Logout(request):
    logout(request)
    return redirect('loginpage')














    
   

