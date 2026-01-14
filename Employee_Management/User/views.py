from django.shortcuts import render, get_object_or_404
from .models import Employee, Attendance
from .emp_qr_code import generate_qr_code
from django.http import HttpResponse, JsonResponse
from django.utils import timezone
from django.urls import reverse
from django.conf import settings
from datetime import datetime, timedelta
import socket
import os

from .forms import SignUpForm  , Login 
from django.http import HttpResponse , HttpResponseRedirect
from django.contrib import messages
from django.contrib.auth import authenticate , login , logout
from django.shortcuts import redirect
# Create your views here.


def get_local_ip():
    """Get the local network IP address (e.g., 192.168.x.x)"""
    try:
        # Connect to a remote address to determine local IP
        # This doesn't actually send data, just determines the route
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        # Fallback to localhost if unable to determine IP
        return "127.0.0.1"

def home(request):
    get_all_data = Employee.objects.all()
    
    context = {
        "emp_data":get_all_data
    }
    
    return render(request,"User/index.html",context)

def generate_qr(request, emp_id):
    try:
        employee = Employee.objects.get(id=emp_id)
        
        # Get attendance path
        attendance_path = reverse('mark_attendance', args=[emp_id])
        
        # Priority 1: Use SCAN_BASE_URL environment variable if set
        # This is the preferred method for consistent QR codes
        scan_base_url = os.environ.get('SCAN_BASE_URL', '') or getattr(settings, 'SCAN_BASE_URL', '')
        
        if scan_base_url:
            # Remove trailing slash if present, then add attendance path
            base_url = scan_base_url.rstrip('/')
            attendance_url = f"{base_url}{attendance_path}"
        else:
            # Priority 2: Use request host, but replace localhost/127.0.0.1 with local IP
            scheme = request.scheme  # http or https
            host = request.get_host()  # domain name (e.g., localhost:8000 or yourdomain.com)
            
            # If host is localhost or 127.0.0.1, replace with local network IP
            # This allows mobile devices on the same network to access the server
            if 'localhost' in host or '127.0.0.1' in host:
                local_ip = get_local_ip()
                # Extract port if present (e.g., "localhost:8000" -> ":8000")
                port = ''
                if ':' in host:
                    port = ':' + host.split(':')[1]
                host = f"{local_ip}{port}"
            
            attendance_url = f"{scheme}://{host}{attendance_path}"
        
        # Generate QR code with URL instead of plain text
        # When scanned, this URL will open in browser and mark attendance
        qr_code = generate_qr_code(attendance_url)
        
        employee.qr_code.save('qr_code.png', qr_code)
        return render(request, 'User/qr_generated.html', {'employee': employee})
    except Employee.DoesNotExist:
        return HttpResponse("Template do not render")
    
    
    
    
    
def admin_logout(request):
    logout(request)
    return HttpResponseRedirect("/")
    

def admin_signup(request):
    form = SignUpForm()
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            messages.success(request, 'Congratulations you have become a author ...!')
            user = form.save()
           
            # group = Group.objects.get(name="Author")
            # user.groups.add(group)
            # form = SignUpForm()
    else:   
         form = SignUpForm()

    return render(request,"User/register.html",{"form":form})

def admin_login(request):
    # if not  request.user.is_authenticated:
        if request.method == "POST":
            form = Login(request=request , data = request.POST)
            # form = Login(request.POST)
            if form.is_valid():
                username = request.POST['username']
                password = request.POST['password']
                user = authenticate(request, username=username, password=password)
                if user is not None:
                    login(request, user)
                    return HttpResponseRedirect("/Emp_admin/")           
        else:
            form = Login()
        return render(request,"User/login.html",{"form":form})
    # else:
    #     return render(request,"User/login.html")

def mark_attendance(request, emp_id):
    """Handle attendance entry/exit when QR code is scanned"""
    try:
        employee = get_object_or_404(Employee, id=emp_id)
        
        # Get today's date range
        today_start = timezone.now().replace(hour=0, minute=0, second=0, microsecond=0)
        today_end = today_start + timedelta(days=1)
        
        # Check if employee has already marked attendance today
        today_attendance = Attendance.objects.filter(
            employee=employee,
            timestamp__gte=today_start,
            timestamp__lt=today_end
        ).order_by('-timestamp')
        
        attendance_type = "Entry"
        message = f"Attendance marked successfully! Entry time: {timezone.now().strftime('%Y-%m-%d %H:%M:%S')}"
        
        # If there's an entry today, this could be exit (for future enhancement)
        # For now, we'll just record each scan as attendance
        if today_attendance.exists():
            # Check if last attendance was more than 4 hours ago (could be exit)
            last_attendance = today_attendance.first()
            time_diff = timezone.now() - last_attendance.timestamp
            
            if time_diff.total_seconds() > 14400:  # 4 hours in seconds
                attendance_type = "Exit"
                message = f"Attendance marked successfully! Exit time: {timezone.now().strftime('%Y-%m-%d %H:%M:%S')}"
        
        # Create new attendance record
        attendance = Attendance.objects.create(employee=employee)
        
        context = {
            'employee': employee,
            'attendance_type': attendance_type,
            'message': message,
            'timestamp': attendance.timestamp.strftime('%Y-%m-%d %H:%M:%S')
        }
        
        return render(request, 'User/attendance_success.html', context)
        
    except Employee.DoesNotExist:
        return HttpResponse("Employee not found", status=404)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}", status=500)

    