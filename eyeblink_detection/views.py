from django.http import HttpResponse
from django.shortcuts import render
from django.shortcuts import redirect,get_object_or_404 
# FILE UPLOAD AND VIEW
from  django.core.files.storage import FileSystemStorage
# SESSION
from django.conf import settings
from .models import *
from django.contrib import messages
import subprocess
import os

def first(request):
    return render(request,'index.html')

def index(request):
    return render(request,'index.html')


def reg(request):
    return render(request,'register.html')


def addreg(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        print('POST data:', request.POST)  # Debug print
        if not all([name, email, phone, password]):
            return render(request, 'register.html', {'message': "All fields are required!", 'error': True})
        try:
            if register.objects.filter(email=email).exists():
                return render(request, 'register.html', {'message': "Email already exists!", 'error': True})
            else:
                ins = register(name=name, email=email, phone=phone, password=password)
                ins.save()
                return render(request, 'register.html', {'message': "Successfully Registered"})
        except Exception as e:
            return render(request, 'register.html', {'message': f"Error: {e}", 'error': True})
    return render(request, 'register.html')

def login(request):
     return render(request,'login.html')
    



def addlogin(request):
    email=request.POST.get('email')
    password=request.POST.get('password')
    if email=='admin@gmail.com' and password =='admin':
        request.session['logint']=email
        return render(request,'index.html')
    elif register.objects.filter(email=email,password=password).exists():
        if register.objects.filter(email=email,password=password,status='blocked').exists():
            return render(request,'login.html',{'message':"Your account is blocked. Please contact the administrator.", 'error': True})
        user=register.objects.get(email=email,password=password)
        request.session['uid']=user.id
        return render(request,'index.html')
    else:
        return render(request,'login.html',{'message':"Invalid email or password", 'error': True})
    



def logout(request):
    session_keys=list(request.session.keys())
    for key in session_keys:
          del request.session[key]
    return redirect(first)

def viewuser(request):
    data=register.objects.all()
    return render(request,'viewuser.html',{'data':data})

def delete_user(request, user_id):
    if 'logint' not in request.session:
        return redirect('login')
    
    try:
        user = get_object_or_404(register, id=user_id)
        user.delete()
        messages.success(request, "User deleted successfully!")
    except Exception as e:
        messages.error(request, f"Error deleting user: {str(e)}")
    
    return redirect('viewuser')

def block_user(request, user_id):
    if 'logint' not in request.session:
        return redirect('login')
    
    try:
        user = get_object_or_404(register, id=user_id)
        user.status = 'blocked'
        user.save()
        messages.success(request, "User blocked successfully!")
    except Exception as e:
        messages.error(request, f"Error blocking user: {str(e)}")
    
    return redirect('viewuser')

def unblock_user(request, user_id):
    if 'logint' not in request.session:
        return redirect('login')
    
    try:
        user = get_object_or_404(register, id=user_id)
        user.status = 'success'
        user.save()
        messages.success(request, "User unblocked successfully!")
    except Exception as e:
        messages.error(request, f"Error unblocking user: {str(e)}")
    
    return redirect('viewuser')

def add_patient(request):
    if 'uid' not in request.session:
        return redirect('login')
    
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        emergency_contact = request.POST.get('emergency_contact')
        
        if not all([name, age, gender, emergency_contact]):
            messages.error(request, "All fields are required!")
            return render(request, 'add_patient.html')
        
        try:
            age = int(age)
            if age <= 0:
                messages.error(request, "Age must be a positive number!")
                return render(request, 'add_patient.html')
        except ValueError:
            messages.error(request, "Age must be a valid number!")
            return render(request, 'add_patient.html')
        
        user = register.objects.get(id=request.session['uid'])
        patient = Patient(
            name=name,
            age=age,
            gender=gender,
            emergency_contact=emergency_contact,
            created_by=user
        )
        patient.save()
        messages.success(request, "Patient added successfully!")
        return redirect('view_patients')
    
    return render(request, 'add_patient.html')

def view_patients(request):
    if 'uid' not in request.session and 'logint' not in request.session:
        return redirect('login')
    
    if 'logint' in request.session:
        # Admin can view all patients
        patients = Patient.objects.all().select_related('created_by')
        is_admin = True
    else:
        # Regular users can only view their own patients
        user = register.objects.get(id=request.session['uid'])
        patients = Patient.objects.filter(created_by=user)
        is_admin = False
    
    return render(request, 'view_patients.html', {'patients': patients, 'is_admin': is_admin})

def eye_blink_detection(request, patient_id):
    if 'uid' not in request.session:
        return redirect('login')
    
    try:
        user = register.objects.get(id=request.session['uid'])
        patient = Patient.objects.get(id=patient_id, created_by=user)
        
        # Log the activity
        UserActivity.objects.create(
            user=user,
            patient=patient,
            activity_type='eye_blink_detection',
            details=f'Started eye blink detection for patient: {patient.name}'
        )

        venv_python = os.path.join(settings.BASE_DIR, 'myenv', 'Scripts', 'python.exe')
        
        # Launch the eye blink detection script
        script_path = os.path.join(settings.BASE_DIR, 'eye_blink_det', 'eyeblink.py')
        #subprocess.Popen(['python', script_path])
        subprocess.Popen([venv_python, script_path])
        
        messages.success(request, f"Eye Blink Detection started for patient: {patient.name}")
        return redirect('view_patients')
        
    except Patient.DoesNotExist:
        messages.error(request, "Patient not found or access denied.")
        return redirect('view_patients')
    except Exception as e:
        messages.error(request, f"Error starting eye blink detection: {str(e)}")
        return redirect('view_patients')

def view_activity_logs(request):
    if 'uid' not in request.session and 'logint' not in request.session:
        return redirect('login')
    
    if 'logint' in request.session:
        # Admin can view all activities
        activities = UserActivity.objects.all().order_by('-timestamp')
        is_admin = True
    else:
        # Regular users can only view their own activities
        user = register.objects.get(id=request.session['uid'])
        activities = UserActivity.objects.filter(user=user).order_by('-timestamp')
        is_admin = False
    
    return render(request, 'view_activity_logs.html', {'activities': activities, 'is_admin': is_admin})

def launch_app(request):
    # script_path = os.path.join(settings.BASE_DIR, 'eye_blink_det', 'eyeblink.py')
    # subprocess.Popen(['python', script_path])
    os.system('python eye_blink_det/eyeblink.py')
    return HttpResponse("Eye Blink Detection App Launched!")