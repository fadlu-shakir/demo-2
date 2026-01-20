from django.shortcuts import render,redirect
from django.http.response import HttpResponse

# Create your views here.

def firstRequest(request):
    return HttpResponse("Request hit")
def secondRequest(request):
    return HttpResponse("second Request hit"),
def homeView(request):
    username="Fadlu"
    technologies=["HTML","Css","Js","Python","Django","Django reset framework","React.Js","Git & Github"]
    return render(request,'home.html',{'uname':username, 'data':technologies})

def courseView(request):
    courselist=[
        {"id":1,"title":"PYTHON FULL STACK","technologies":"HTML,CSS,js,PYTHON,DJANGO","fee":25000},
        {"id":2,"title":"MERN FULL STACK","technologies":"HTML,CSS,js,react.js","fee":45000},
        {"id":3,"title":"ASP.NET FULL STACK","technologies":"HTML,CSS,js,ASP.NET,c#","fee":40000},
        {"id":4,"title":"testing","technologies":"automation,manual,java,selenium","fee":20000},
    ]
    return render(request,"courses.html",{"data":courselist})

def addcourseView(request):
    return render(request,"addcourse.html")

def submitcourseView(request):
    print(request.POST.get('title'))
    print(request.POST.get('techs'))
    print(request.POST.get('fee'))
    return redirect('home')
