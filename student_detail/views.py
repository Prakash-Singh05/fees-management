from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from datetime import datetime
from dateutil.relativedelta import relativedelta

from userAccounts.models import Account
from .models import Student, Installment


def add_stu_view(request):
    if request.method == 'POST':
        stu_name = request.POST['student_name']
        father_name = request.POST['student_father_name']
        mother_name = request.POST['student_mother_name']
        stu_dob = request.POST['student_dob']
        stu_class = request.POST['student_class']
        Student.objects.create(
            student_name=stu_name,
            student_father_name=father_name,
            student_mother_name=mother_name,
            student_dob=stu_dob,
            student_class=stu_class
        )
        messages.success(request, "Student added Successfully🎊🎉")
        return redirect('View_stu')
    return render(request, 'super_dash/add_stu.html')


def view_stu_view(request):
    query = request.GET.get('q')
    if query:
        user = Student.objects.filter(student_name__icontains=query)
    else:
        user = Student.objects.all().order_by('student_name')
    return render(request, 'super_dash/view_stu.html', {'user': user})


def stu_fees(request, stu_id):
    student = get_object_or_404(Student, id=stu_id)
    last_installment = Installment.objects.filter(student=student).order_by('-paid_date').first()
    latest_installment = Installment.objects.filter(student=student).order_by('-installment_number').first()

    last_date = last_installment.paid_date if last_installment else student.stu_add_date
    next_installment_number = (latest_installment.installment_number + 1) if latest_installment else 1
    
    next_installment_date = last_date + relativedelta(months=1)

    if request.method == 'POST':
        fee_installment_date = request.POST['fee_installment_date']
        fee_collected_date = request.POST['fee_collect_date']
        is_fees = request.POST.get('is_fees') == 'on'

        try:
            fee_installment_date = datetime.strptime(fee_installment_date, "%Y-%m-%d").date()
            fee_collected_date = datetime.strptime(fee_collected_date, "%Y-%m-%d").date()
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect('stu_fees', stu_id=stu_id)

        Installment.objects.create(
            student=student,
            installment_number=next_installment_number,
            fee_status=is_fees,
            installment_date=fee_installment_date,
            paid_date=fee_collected_date
        )
        student.is_fees = False
        student.fee_collect_date = fee_collected_date
        student.save()
        messages.success(request, "Fees submitted successfully.")
        return redirect('stu_detail', stu_id=stu_id)

    return render(request, 'collect_fee.html', {
        'data': student,
        'inst': latest_installment,
        'last_date': last_date,
        'inst_date': next_installment_date,
        'next_installment_number': next_installment_number,
    })


def stu_detail(request, stu_id):
    student = get_object_or_404(Student, pk=stu_id)
    request.session['id'] = student.pk
    request.session['name'] = student.student_name

    if student.is_fees:
        paid_count = student.installments.filter(fee_status=True).count()
        next_date = student.stu_add_date + relativedelta(months=paid_count)
        request.session['inst_date'] = next_date

        if Installment.objects.filter(installment_number=paid_count).exists():
            messages.error(request, "You can't pay same installment fee again")

    last_installment = Installment.objects.filter(student=student).order_by('-paid_date').first()
    last_date = last_installment.paid_date if last_installment else None
    installments = student.installments.all().order_by('installment_number')

    return render(request, 'stu_detail.html', {
        'student': student,
        'installments': installments,
        'last_date': last_date,
        'paid_count': student.installments.filter(fee_status=True).count(),
        'next_fee_date': student.next_fee_date(),
    })


def edit_stu(request, stu_id):
    student = get_object_or_404(Student, id=stu_id)
    if request.method == 'POST':
        student.student_name = request.POST['student_name']
        student.student_father_name = request.POST['student_father_name']
        student.student_mother_name = request.POST['student_mother_name']
        student.student_dob = request.POST['student_dob']
        student.student_class = request.POST['student_class']
        student.save()
        return redirect('View_stu')
    return render(request, 'edit_stu.html', {'student': student})


def stu_delete(request, stu_id):
    student = get_object_or_404(Student, id=stu_id)
    student.delete()
    return redirect('View_stu')


def user_acc_view(request):
    user = Account.objects.all()
    return render(request, 'super_dash/user_acc.html', {'user': user})


def edit_user(request, stu_id):
    user = get_object_or_404(Account, pk=stu_id)
    if request.method == 'POST':
        user.username = request.POST['username']
        user.first_name = request.POST['first_name']
        user.last_name = request.POST['last_name']
        user.email = request.POST['email']
        user.phone_number = request.POST['phone']
        user.is_superuser = request.POST.get('is_superuser') == 'on'
        user.save()
        messages.success(request, "User Edit successfully.")
        return redirect('user_acc')


def delete_user(request, stu_id):
    user = get_object_or_404(Account, pk=stu_id)
    user.delete()
    return redirect('user_acc')
