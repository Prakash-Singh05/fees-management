from django.contrib import messages
from django.shortcuts import redirect, render
from django.contrib.auth.hashers import make_password, check_password
from student_detail.models import Installment, Student
from userAccounts.models import Account

# -------------------------------
# ✅ Register View
# -------------------------------
def register(request):
    if request.method == 'POST':
        u_name = request.POST['username']
        f_name = request.POST['f_name']
        l_name = request.POST['l_name']
        u_email = request.POST['email']
        u_phone = request.POST['phone']
        u_image=request.FILES['image']
        password = request.POST['password']
        c_password = request.POST['confirm_password']

        if password != c_password:
            messages.error(request, "Password does not match (try again)")
            return redirect('register')

        if Account.objects.filter(username=u_name).exists():
            messages.error(request, "This username is already taken")
            return redirect('register')

        if Account.objects.filter(email=u_email).exists():
            messages.error(request, "This email address is already taken")
            return redirect('register')  # ✅ added redirect here

        hashed_password = make_password(password)
        user = Account.objects.create(
            username=u_name,
            first_name=f_name,
            last_name=l_name,
            email=u_email,
            phone_number=u_phone,
            user_image=u_image,
            password=hashed_password
        )
        user.save()
        messages.success(request, "Your account was created successfully 🎊🎉")
        return redirect('login')

    return render(request, 'register.html')


# -------------------------------
# ✅ Login View
# -------------------------------
def login_view(request):
    if request.session.get('uname'):
        return redirect('dashboard')

    if request.method == 'POST':
        u_name = request.POST['username']
        password = request.POST['password']
        user = Account.objects.filter(username=u_name).first()
        if user and check_password(password, user.password):
            request.session['uname'] = u_name
            request.session['fname'] = user.first_name
            request.session['lname'] = user.last_name
            request.session['email'] = user.email
            request.session['img'] = user.user_image.url 
            request.session['is_superuser']=user.is_superuser
            request.session['is_superuser'] = user.is_superuser  # ✅ Save role in session
            return redirect('dashboard')
        else:
            messages.error(request, "Username or password does not match (try again)")
            return redirect('login')
    return render(request, 'login.html')


# -------------------------------
# ✅ Dashboard View
# -------------------------------
def dashboard(request):
    if not request.session.get('uname') and request.session.get('img'):
        messages.error(request, "You are logged out")
        return redirect('login')
    if request.session.get('is_superuser'):
        students= Student.objects.count()
        user=Account.objects.count()
        users=Account.objects.all()
        s_user = Account.objects.filter(is_superuser=True).count()
        fee_stu=Installment.objects.all()

        return render(request, 'dashboard/main_dashboard.html',{'student':students,'user':user,'users':users,'s_user':s_user,'fee_stu':fee_stu})  # Superuser dashboard
    elif request.session.get('img'):
        return render(request, 'dashboard/dashboard.html')  # Normal user dashboard


# -------------------------------
# ✅ Logout View
# -------------------------------
def logout(request):
    request.session.flush()
    return redirect('login')
