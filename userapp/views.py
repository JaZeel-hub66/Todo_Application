from django.shortcuts import render,redirect

from django.views.generic import View

from userapp.models import User

from userapp.forms import  UserregistrationFrom

from django.contrib.auth import authenticate,login,logout

# Create your views here.


class Userregisterview(View):

    def get(self,request):

        form =  UserregistrationFrom()

        return render (request,"signup.html",{"form":form})


    def post(self,request):
        print(request.POST)

        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        password = request.POST.get('password')
        email = request.POST.get('email')

        User.objects.create_user(username=username,
                                first_name=first_name,
                                last_name=last_name,
                                password=password,
                                email=email)



        form = UserregistrationFrom()

        return redirect("login")

class Userloginview(View):

    def get(self,request):

        return render(request,"signin.html")

    def post(self,request):

        username = request.POST.get("username")

        password = request.POST.get("password")

        user= authenticate(request,username=username,password=password)

        if user:

            login(request,user)

            return redirect("home")

        return render(request,"signin.html")

class Logoutview(View):

    def get(self,request):

        logout(request)

        return redirect ("login")
    
