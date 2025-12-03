from django.shortcuts import render,get_object_or_404,redirect
from .models import employee,flower,colour
from django.contrib import messages
from .models import profile
# Create your views here.
def description(request):
    if request.method=='POST':
        username=request.POST['username']
        firstname=request.POST['firstname']
        lastname=request.POST['lastname']
        salary=request.POST['salary']
        country=request.POST['country']
        password=request.POST['password']
        m=employee.objects.create(username=username,firstname=firstname,lastname=lastname,salary=salary,country=country,password=password)
        m.save()
        messages.info(request,'added successfully...')
    return render(request,'descri.html')
    
def viewdescription(request):
   n=employee.objects.all()  
   r={'l':n} 
   return render(request,'viewdescri.html',r) 


def edit(request,id):
    m=get_object_or_404(employee,id=id)
    if request.method=='POST':
        username=request.POST['username']
        firstname=request.POST['firstname']
        lastname=request.POST['lastname']
        salary=request.POST['salary']
        country=request.POST['country']
        password=request.POST['password']
        m.username=username
        m.firstname=firstname
        m.lastname=lastname
        m.salary=salary
        m.country=country
        m.password=password
        m.save()
    m=employee.objects.filter(id=id)
    return render(request,'edi.html',{'i':m})

def delete(request,id):
    employee.objects.filter(id=id).delete()
    return redirect(viewdescription)



def login(request):
    if 'username' in request.session:
        return redirect(viewdescription)
    if request.method =='POST':
        username=request.POST['username']
        password=request.POST['password']
        try:
            employee.objects.get(username=username,password=password)
            request.session['username']=username
            return redirect(viewdescription)
        except:
            print("user credintional is not valid")
            messages.info(request,'login was failed')

    return render(request,'log.html') 


def register(request):
    if request.method=='POST':
        username=request.POST['username']
        age=request.POST['age']
        place=request.POST['place']
        gender=request.POST['gender']
        email=request.POST['email']
        password=request.POST['password']
        image=request.FILES['image']
        m=profile.objects.create(username=username,age=age, place=place, gender=gender,image=image,email=email,password=password)
        m.save() 
        messages.info(request,'data added sucessfully ...')
    return render(request,'pro.html')


def viewregister(request):
    n=profile.objects.all()
    r={'l':n}
    return render(request,'viewregi.html',r)



def edit_register(request,id):
    m=get_object_or_404(profile,id=id)
    if request.method=='POST':
        username=request.POST['username']
        age=request.POST['age']
        place=request.POST['place']
        gender=request.POST['gender']
        password=request.POST['password']
        email=request.POST['email']
        image=request.FILES['image']
        m.username=username
        m.age=age
        m.place=place
        m.gender=gender
        m.password=password
        m.email=email
        m.image=image
        m.save()
    m=profile.objects.filter(id=id)
    return render(request,'ediregi.html',{'i':m})


def delete_register(request,id):
    profile.objects.filter(id=id).delete()
    return redirect(viewregister)



def log_in(request):
    if 'username' in request.session:
        return redirect(viewregister)
    if request.method =='POST':
        username=request.POST['username']
        password=request.POST['password']
        try:
            profile.objects.get(username=username,password=password)
            request.session['username']=username
            messages.info(request,'login successfully')
            return redirect(viewregister)
            
        except:
            print("user credential is not valid")
            messages.info(request,'login was failed') 
    
    return render(request,'lo.html')

def logout(request):
    if 'username'in request.session:
        request.session.flush()
        messages.info(request,"logout successfully....")
    return redirect("register")     
















