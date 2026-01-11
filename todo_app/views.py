from django.shortcuts import render,redirect

from django.views.generic import View,UpdateView

from todo_app.forms import *

from todo_app.models import Usermodel

from django.urls import reverse_lazy

from django.db.models import Q




# Create your views here.

class GenarateTaskview(View):

    def get(self,request):

        form = Taskaddform()

        return render(request,"task_add.html",{"form":form})

    def post(self,request):

        form = Taskaddform(request.POST)

        if form.is_valid():

            tasks=form.save(commit = False)

            tasks.user=request.user

            tasks.save()

        return redirect("home")
        
class HomePageview(View):

    def get(self,request):
        
        if request.user.is_authenticated:
             

            task=Usermodel.objects.filter(user=request.user)

            return render(request,"home.html",{"tasks":task})
        
        return render(request,"home.html")
    
class TaskUpdate(UpdateView):

    model = Usermodel

    form_class = Taskaddform

    template_name = 'task_upd.html'

    success_url = reverse_lazy('home')

    def get_queryset(self):

        return Usermodel.objects.filter(user = self.request.user)
    
class TaskDelete(View):

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        task = Usermodel.objects.get(id=id)

        task.delete()

        return redirect("home")
    
class TaskCompleted(View):

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        data = Usermodel.objects.get(id=id)

        data.is_completed = True

        data.save()

        return redirect("home")
    
class SearchView(View):
    
    def get(self,request):
        
        query=request.GET.get("q")
        
        task=Usermodel.objects.filter(user=request.user)
        
        if query:
            
            task=task.filter(Q(task_name_icontains=query) | Q(priority_icontains=query))
            
        return render(request,"search.html",{"task":task})





    
    





 

