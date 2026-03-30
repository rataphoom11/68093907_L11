from django.shortcuts import render,redirect
from django.http import HttpResponse
from myapp.models import person

# Create your views here.
def index(request):
    all_person = person.objects.all()
    return render(request,"index.html",{"all_person":all_person})

def about(request):
    return render(request,"about.html")

def form(request):
    return render(request,'form.html')

def form(request): # 2. เหลืออันเดียวพอ
    if request.method == "POST":
        name = request.POST.get('fullname') # ดูชื่อให้ตรงกับหน้า HTML
        age = request.POST.get('age')
        
        Person.objects.create(
            name=name,  # 3. เช็คว่าใน models.py ชื่อ field คือ name หรือ fullname
            age=age
        )
        return redirect('/')
    else:
        return render(request, "form.html")
 