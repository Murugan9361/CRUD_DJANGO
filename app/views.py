from django.shortcuts import render
from django.http import HttpResponse,JsonResponse

# Create your views here.

def index(request,user_id):
    return HttpResponse(f"<h1>Murugan</h1> is a User id {user_id}")



def about(request):

    data=[{"name":"Murugan","age":24,"qualification":"B.sc Maths"},{"name":"kumar","age":25,"qualification":"B.sc science"},{"name":"subash","age":14,"qualification":"sslc"}]
    return render(request,'about.html')

def home(request):

    return render(request,'home.html')