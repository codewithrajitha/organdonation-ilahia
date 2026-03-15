from datetime import datetime
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.hashers import check_password, make_password
from django.contrib.auth.models import Group,User
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect


# Create.
from myapp.models import Hospital_Table, Complaint_Table, User_Table, Organ_Table


def index(request):
    return render(request,'index.html')
def login_page(request):
    return render(request,'login.html')

def hospital_index(request):
    return render(request,'hospital/index.html')
#------------------------------------------------------LOGIN PAGE--------------------------------------------------------------------------#
def login_post(request):
    if request.method != "POST":
        return redirect('/myapp/login_get/')

    username = request.POST.get("username")
    password = request.POST.get("password")

    user = authenticate(request, username=username, password=password)

    if user is not None:
        login(request, user)

        if user.groups.filter(name="admin").exists():
            # login(request,user)
            return redirect('/myapp/admin_home/')

        elif user.groups.filter(name="hospital").exists():
            s = Hospital_Table.objects.get(LOGIN_id=user.id)
            if s.status == 'approved':
                return redirect('/myapp/hospital_index/')
            # elif s.status == "Reject":
            #     messages.error(request, "ID is not active, Contact Admin")
            #     return redirect('/myapp/login_get/')

        if user.groups.filter(name="U_ser").exists():
            # login(request,user)
            return redirect('/myapp/user_home/')

        else:
            messages.error(request, "Your account is pending approval")
            return redirect('/myapp/login_page/')

        # else:
        #     messages.error(request, "Invalid user role")
        #     return redirect('/myapp/login_page')

    else:
        messages.error(request, "Invalid username or password")
        return redirect('/myapp/login_page')





#------------------------------------------------ CHANGE PASSWORD---------------------------------------------------------------------------------#
def admin_home(request):
    return render(request,'admin/home.html')

def admin_change_password(request):
    return render(request,'admin/change password.html')

def admin_changepassword_post(request):
    oldpassword = request.POST["currentpassword"]
    newpassword = request.POST["newpassword"]
    confirmpassword = request.POST["confirmpassword"]
    print(request.user)
    if newpassword == confirmpassword:
        f = check_password(oldpassword,request.user.password)
        if f:
            user=request.user
            user.set_password(newpassword)
            user.save()
            logout(request)
            messages.success(request,'password changed success')
            return redirect('/myapp/login_page/')
        else:
            logout(request)
            messages.success(request,'password updated success')
            return redirect('/myapp/login_page/')
    else:
        return HttpResponse("<script>alert('new and confirm password not equal');")

 #-------------------------------------------ADMIN MODULE----------------------------------------------------------------------------------------
def admin_verify_hospital(request):
    a= Hospital_Table.objects.filter(status='pending')
    return render(request,'admin/verify_hospital.html',{'data':a})

def approve_hospital(request,id):
    a= Hospital_Table.objects.filter(id=id).update(status='approved')
    return redirect('/myapp/admin_verify_hospital/')

def reject_hospital(request,id):
    a= Hospital_Table.objects.get(id=id).update(status='rejected')
    return redirect('/myapp/admin_verify_hospital/')

def approved_hospitals(request):
    a=Hospital_Table.objects.filter(status='approved')
    return render(request,'admin/approved hospitals.html',{'data':a})

def admin_view_user(request):
    a=User_Table.objects.all()
    return render(request,'admin/view_user.html',{'data':a})

def admin_view_complaint(request):
    a=Complaint_Table.objects.all()
    return render(request,'admin/view_complaint.html',{'data':a})

def admin_reply(request,id):
    a=Complaint_Table.objects.get(id=id)
    return render(request,'admin/send_reply.html',{'data':a})

def reply_post(request,id):
    a=Complaint_Table.objects.get(id=id)
    a.reply=request.POST['reply']
    a.save()
    return redirect('/myapp/admin_view_complaint/')

#----------------------------------HOSPITAL MODULE------------------------------------------------------------------------------#
def hospital_register(request):
    return render(request,'hospital/register.html')

def hospital_register_post(request):
    name=request.POST['name']
    email=request.POST['email']
    phone=request.POST['phone']
    place=request.POST['place']
    pin=request.POST['pin']
    district=request.POST['district']
    latitude=request.POST['latitude']
    longitude=request.POST['longitude']
    username=request.POST['username']
    password=request.POST['password']

    user=User.objects.create(username=username,password=make_password(password))
    user.groups.add(Group.objects.get(name='hospital'))
    user.save()

    a=Hospital_Table()
    a.name=name
    a.email=email
    a.phone=phone
    a.place=place
    a.pin=pin
    a.district=district
    a.latitude=latitude
    a.longitude=longitude
    a.status='pending'
    a.LOGIN=user
    a.save()
    return redirect('/myapp/hospital_register')

#-----------------------------HOSPITAL CHANGEPASSWORD--------------------------------#

def hospital_change_password(request):
    return render(request, 'hospital/change password.html')

def hospital_change_password_post(request):
    if request.method == "POST":
        oldpassword = request.POST["currentpassword"]
        newpassword = request.POST["newpassword"]
        confirmpassword = request.POST["confirmpassword"]
        print(request.user)

        if newpassword == confirmpassword:
            f = check_password(oldpassword, request.user.password)

            if f:
                user = request.user
                user.set_password(newpassword)
                user.save()

                logout(request)
                messages.success(request, 'password changed success')
                return redirect('/myapp/login_page/')

            else:
                logout(request)
                messages.success(request, 'password updated success')
                return redirect('/myapp/login_page/')

#-------------------------------------HOSPITAL ORGAN DETAILS----------------------------------------#

def hospital_add_details(request):
    a=Hospital_Table.objects.all()
    return render(request,'hospital/add_organdetails.html',{'data': a})

def add_organ_details_post(request):
    quantity=request.POST['quantity']
    organ_type=request.POST['organ_type']
    organ_condition=request.POST['organ_condition']
    blood_type=request.POST['blood_type']
    a=Organ_Table()
    a.quantity=quantity
    a.organ_type=organ_type
    a.organ_condition=organ_condition
    a.blood_type=blood_type
    a.HOSPITAL=Hospital_Table.objects.get(LOGIN=request.user)
    a.save()
    return redirect('/myapp/hospital_add_details')



def hospital_edit_details(request,id):
    a=Organ_Table.objects.get(id=id)
    return render(request,'hospital/edit_organdetails.html',{'organ':a})


def hospital_edit_details_post(request,id):
    a = Organ_Table.objects.get(id=id)
    a.quantity = request.POST['quantity']
    a.organ_type = request.POST['organ_type']
    a.organ_condition = request.POST['organ_condition']
    a.blood_type = request.POST['blood_type']
    # a.HOSPITAL = Hospital_Table.objects.get(LOGIN=request.user)
    a.save()
    return redirect('/myapp/hospital_view_details/')


def hospital_delete_details(request,id):
    a=Organ_Table.objects.get(id=id)
    a.delete()
    return redirect('/myapp/hospital_view_details/')

def hospital_view_details(request):
    a=request.user
    b=Hospital_Table.objects.get(LOGIN=a)

    data=Organ_Table.objects.filter(HOSPITAL=b)
    return render(request,'hospital/view_organdetails.html',{"data":data})

#--------------------------------HOSPITAL ORGAN REQUEST-------------------------------------------#
def hospital_view_request(request):
    h = Hospital_Table.objects.get(LOGIN=request.user)

    d = Organrequest_Table.objects.filter(
        ORGAN__HOSPITAL=h
    ).order_by('-need_date')

    return render(request,'hospital/view_organrequest.html',{'data':d})




def accept_organ_request(request,id):
    a=Organrequest_Table.objects.get(id=id)
    a.status='approved'
    a.save()
    return redirect('/myapp/hospital_view_request/')
def reject_organ_request(request,id):
    a=Organrequest_Table.objects.get(id=id)
    a.status='rejected'
    a.save()
    return redirect('/myapp/hospital_view_request/')










# def hospital_send_request(request):
#     return render(request,'hospital/send_request.html')

# def hospital_add_post(request):
#
#     return render(request,'hospital/add_donationpost.html')

def hospital_view_post(request):
    h = Hospital_Table.objects.get(LOGIN=request.user)

    data = Organdonationpost_Table.objects.filter(HOSPITAL=h)

    return render(request, 'hospital/view_donationpost.html', {'data': data})



#
# def approve_donation(request,id):
#     obj = Organdonationpost_Table.objects.get(id=id)
#     obj.status = "approved"
#     obj.save()
#     return redirect('/myapp/hospital_view_post/')


from datetime import datetime
from django.shortcuts import redirect
from .blockchain import add_donation_blockchain


def approve_donation(request, id):

    obj = Organdonationpost_Table.objects.get(id=id)

    obj.status = "approved"
    obj.save()

    current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    add_donation_blockchain(
        user_id=obj.USER.id,
        hospital_id=obj.HOSPITAL.id,
        organ=obj.organtype,
        blood=obj.bloodgroup,
        status=obj.status,
        date=current_date
    )

    print("Stored on Blockchain")

    return redirect('/myapp/hospital_view_post/')


def reject_donation(request,id):
    obj = Organdonationpost_Table.objects.get(id=id)
    obj.status = "rejected"
    obj.save()
    return redirect('/myapp/hospital_view_post/')









#----------------------------------ANDRIOD/USER---------------------------------------------------------------#

# def android_login(request):
#     username=request.POST['username']
#     password=request.POST['password']
#     user=authenticate(request,username=username,password=password)
#     if user is not None:
#         if user.groups.filter(name='hospital').exists():
#             login(request,user)
#             return JsonResponse({'status':'ok','lid':str(user.id),'type': 'hospital'})
#
#         elif user.groups.filter(name='U_ser').exists():
#             login(request,user)
#             return JsonResponse({'status':'ok','lid':str(user.id),'type': 'U_ser'})
#
#         else:
#             return JsonResponse({'status':'not ok'})
#     else:
#         return JsonResponse({'status':'not ok'})

#-------------------------------------USER REGISTRATION-------------------------------------------------------------------------#

# def registartion_andriod(request):
#      name = request.POST['name']
#      email = request.POST['email']
#      phone = request.POST['phone']
#      place = request.POST['place']
#      pin = request.POST['pin']
#      district = request.POST['district']
#      photo = request.FILES['photo']
#      username=request.POST['username']
#      password = request.POST['password']
#
#      if User.objects.filter(username=username).exists():
#          return JsonResponse({'status': 'username exists'})
#
#      user = User.objects.create(
#          Username=username,
#          email=email,
#          password=make_password(password)
#      )
#      group, created = Group.objects.get_or_create(name='U_ser')
#      User.groups.add(group)
#      g=User_Table()
#      g.name = name
#      g.email = email
#      g.phone = phone
#      g.place = place
#      g.pin = pin
#      g.district = district
#      g.photo = photo
#      g.LOGIN = user
#      g.save()
#      return JsonResponse ({'status': 'status success'})

#--------------------------------------------------VIEW PROFILE-------------------------------------------------------------#
# def android_view_profile(request):
#     c=request.POST['lid']
#     g=User_Table.objects.get(LOGIN_id=c)
#     return JsonResponse ({'status': 'success', 'id':g.id,
#         'name':g.name,
#         'email':g.email,
#         'phone':g.phone,
#         'place':g.place,
#         'pin':g.pin,
#         'district':g.district,
#         'photo':g.photo,})


#--------------------------------------------------VIEW HOSPITAL-------------------------------------------------------------#
# def android_view_hospital(request):
#     c = request.POST['lid']
#     g = Hospital_Table.objects.get(status="Approve")
#
#     return JsonResponse({
#         'status': 'success',
#         'id': g.id,
#         'name': g.name,
#         'email': g.email,
#         'phone': g.phone,
#         'place': g.place,
#         'pin': g.pin,
#         'district': g.district,
#         'latitude': g.latitude,
#         'longitude': g.longitude,
#         'status': g.status,
#     })

#----------------------------------------------------USER MODULE------------------------------------------------------#
def user_home(request):
    return render(request,'User/home.html')



#----------------------------------------------------USER REGISTRATION--------------------------------------------------#
def user_register(request):
    return render(request,'User/register.html')

def user_register_post(request):
    name=request.POST['name']
    email=request.POST['email']
    phone=request.POST['phone']
    place=request.POST['place']
    pin=request.POST['pin']
    district=request.POST['district']

    username=request.POST['username']
    password=request.POST['password']

    if not all([name,email,phone,place,pin,district]):
        messages.error(request, "ALL fields are required")
        return redirect('/myapp/user_register')

    photo = request.FILES.get('photo')
    if not photo:
        messages.error(request, "Photo is required")
        return redirect('/myapp/user_register')

    fs = FileSystemStorage()
    path = fs.save(photo.name,photo)

    if User.objects.filter(username=username).exists():
        messages.error(request, "Username already exists")
        return redirect('/myapp/user_register')

    user = User.objects.create(
        username = username,
        password = make_password(password)
    )

    user_group = Group.objects.get(name='U_ser')
    user.groups.add(user_group)
    user.save()

    r=User_Table()
    r.name = name
    r.email = email
    r.phone = phone
    r.place = place
    r.pin = pin
    r.district = district
    r.photo = path

    r.LOGIN = user
    r.save()

    messages.success(request,"User Registered successfully")
    return redirect('/myapp/user_register')


#-----------------------------------------SEND COMPLAINT---------------------------------------------------------------#

def user_view_profile(request):
    a = User_Table.objects.get(LOGIN_id=request.user.id)
    return render(request,'User/view_profile.html',{'i':a})

def user_view_hospital(request):
    a = Hospital_Table.objects.filter(status="approved")
    return render(request,'User/view_hospital.html',{'data':a})
#-------------------------DROPDOWN ---------------------------#
def user_donation(request,id):
    request.session['id']=id
    return render(request,'User/donation.html')



from django.shortcuts import render, redirect
from .models import *

def user_organ_donation_post(request):
    organtype = request.POST['organtype']
    bloodgroup = request.POST['bloodgroup']
    age = request.POST['age']

    hospital_obj = Hospital_Table.objects.get(id=request.session['id'])
    user_obj = User_Table.objects.get(LOGIN_id=request.user)

    obj = Organdonationpost_Table()
    obj.HOSPITAL = hospital_obj
    obj.USER = user_obj
    obj.organtype = organtype
    obj.bloodgroup = bloodgroup
    obj.age = age
    obj.status = 'pending'
    obj.save()

    return redirect('/myapp/user_view_hospital/')

from django.shortcuts import render
from .blockchain import get_donations_by_user_id


def user_view_my_donations(request):

    uid = request.user

    user = User_Table.objects.get(LOGIN_id=uid)

    raw_blockchain_data = get_donations_by_user_id(user.id)

    donations = []

    for donation in raw_blockchain_data:

        try:
            h_obj = Hospital_Table.objects.get(id=donation['hospitalId'])
            hospital_name = h_obj.name
        except:
            hospital_name = "Unknown"

        donations.append({
            "hospital_name": hospital_name,
            "organType": donation["organType"],
            "bloodGroup": donation["bloodGroup"],
            "status": donation["status"],
            "date": donation["date"]
        })

    print(donations)

    return render(
        request,
        'User/view_my_donations.html',
        {'data': donations}
    )
#-------------------------------------------------------------#
def user_donation_request(request,id):
    request.session['id']=id
    return render(request,'User/donation_request.html')


from django.shortcuts import render, redirect
from .models import Organ_Table, Organrequest_Table

def user_donation_request_post(request):
    blood_group = request.POST['blood_group']
    medical_condition = request.POST['medical_condition']

    medical_report = request.FILES['medical_report']
    need = request.POST['need_date']

    organ_id = request.session['id']
    organ = Organ_Table.objects.get(id=organ_id)
    u=User_Table.objects.get(LOGIN=request.user)

    user_request = Organrequest_Table(
        USER=u,
        ORGAN=organ,
        medical_condition=medical_condition,
        blood_group=blood_group,
        medical_report=medical_report,
        date=datetime.now().date(),
        need_date=need,
        status='requested'
    )
    user_request.save()

    return redirect('/myapp/user_view_hospital/')


from django.shortcuts import render
from .models import Organrequest_Table, User_Table


def user_view_status(request):

    log_id = request.user
    user_record = User_Table.objects.get(LOGIN_id=log_id)

    results = Organrequest_Table.objects.filter(USER=user_record).select_related('ORGAN', 'ORGAN__HOSPITAL').order_by(
        '-date')

    return render(request, 'User/view_status.html', {'data': results})
#---------------------DROPDOWN-------------------------------#
def user_complaint_page(request):
    return render(request, 'User/view_organs.html')
#-------------------------------------------------------------#
def user_complaint_get(request):
    return render(request,'User/sent_complaint.html')
def user_complaint(request):
    a=request.user
    d=request.POST['complaint']
    v=User_Table.objects.get(LOGIN=a)
    g=Complaint_Table()
    g.USER=v
    g.complaint=d
    g.reply='pending'
    g.date=datetime.now().date()
    g.save()
    messages.success(request, "Your complaint has been submitted successfully!")
    return redirect('/myapp/user_complaint_get/')

def user_view_reply(request):
    a=User_Table.objects.get(LOGIN=request.user)
    data=Complaint_Table.objects.filter(USER=a)
    return render(request,'User/view_reply.html',{'data':data})

def logout_all(request):
    logout(request)
    return redirect('/myapp/login_page/')


from django.shortcuts import render, get_object_or_404
from .models import Hospital_Table, Organ_Table


def user_view_hospital_organs(request, hospital_id):
    hospital = Hospital_Table.objects.get(id=hospital_id)
    organs = Organ_Table.objects.filter(HOSPITAL=hospital)

    return render(request, 'User/view_organs.html', {
        'hospital': hospital,
        'organs': organs
    })