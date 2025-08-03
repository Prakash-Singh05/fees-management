from django.contrib import admin

from student_detail.models import Installment, Student

# Register your models here.

class StudentAdmin(admin.ModelAdmin):
    list_display=('student_name','student_class','is_fees')

admin.site.register(Student,StudentAdmin)

class InstallmentAdmin(admin.ModelAdmin):
    list_display=('student','installment_number','installment_date','paid_date')

admin.site.register(Installment,InstallmentAdmin)
