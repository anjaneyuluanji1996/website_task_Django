from django.shortcuts import render
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def employees(request):
    employees = [
        {'id': 101, 'name': 'Rahul', 'domain': 'Backend'},
        {'id': 102, 'name': 'Anita', 'domain': 'Frontend'},
        {'id': 103, 'name': 'Arjun', 'domain': 'Testing'},
    ]
    return render(request, 'employees.html', {'employees': employees})

def about(request):
    return render(request, 'about.html')

