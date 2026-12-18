from django.shortcuts import render,redirect
from  .models import jobApplicant

def showApplicant(request):
    obj = jobApplicant.objects.all()
    return render(request,'show_applicants.html', {'obj': obj})

def funct(request):
    return render(request,'index.html')

def createApplicant(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        exp = request.POST.get('exp')
        if name and exp:
            jobApplicant.objects.create(name=name,experience=exp)
            return redirect('index')
    return redirect('index')

def search(request):
    if request.method == 'POST':
        name = request.POST.get('search')
        bruh = jobApplicant.objects.filter(name=name)
        if bruh:
            return render(request,'search.html',{'bruh':bruh})
    return redirect('index')

def delete(request):
    try:
        if request.method == 'POST':
            name = request.POST.get('delete')
            applicant = jobApplicant.objects.filter(name=name)
            if applicant:
                applicant.delete()
            return redirect('index')
    except:
        return redirect('index')
