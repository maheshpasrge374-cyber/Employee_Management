from django.shortcuts import render
from User.models import Employee
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404

# Create your views here.

@login_required
def Home(request):
    return render(request,"Admin/index.html")
    
    
    
def add_employee(request):
   
    if request.method == 'POST':
        name = request.POST.get("name")
        address = request.POST.get("address")
        phone = request.POST.get("phone")
        
        emp_data = Employee(name=name,address=address,phone=phone)
        emp_data.save()
    return render(request,"Admin/add_employee.html")



def show_employee(request):
    get_data = Employee.objects.all()

    return render(request,"Admin/show_employee.html",{"emp_data":get_data})



def delete_emp(request,pk):
    if request.method == 'POST':
        get_data = Employee.objects.get(id=pk)
        get_data.delete()
        return redirect("/Emp_admin/show_emp/")
    
    
def edit_emp(request,pk):
    employee = get_object_or_404(Employee, pk=pk) 
    if request.method == 'POST':
        update_name = request.POST.get("update_name")
        update_address = request.POST.get("update_address")
        update_phone = request.POST.get("update_phone")
        
        update_data = Employee(id=pk,name=update_name,address=update_address,phone=update_phone)
        update_data.save()
        return redirect("/Emp_admin/show_emp/")

    get_all_data = Employee.objects.all()
    context = {
            "emp_data":get_all_data,
             "employee": employee 
        }
    return render(request,"Admin/edit_employee.html",context)
    