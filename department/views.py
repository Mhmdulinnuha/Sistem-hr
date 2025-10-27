from django.shortcuts import render
from django.http import HttpResponse
from .forms import DepartmentForm
from django.shortcuts import redirect
from .models import Department

def create_department(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list')
    else:
        form = DepartmentForm()
    return render(request, 'department/create.html', {'form': form})        
        

def department_list(request):
    department = Department.objects.all()
    return render(request, 'department/list.html', {'departments': department})

def update_department(request, pk):
    department = Department.objects.get(department_id=pk)
    
    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=department)
        if form.is_valid():
            form.save()
            return redirect('list')
    else:
        form = DepartmentForm(instance=department)
    return render(request, 'department/update.html', {'form': form})        

def delete_department(request, pk):
    employee = Department.objects.get(department_id=pk)
    if request.method == 'POST':
        employee.delete()
        return redirect('list')
# Create your views here.

