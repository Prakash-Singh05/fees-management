from django.db import models
from dateutil.relativedelta import relativedelta
from datetime import date

class Student(models.Model):
    student_name = models.CharField(max_length=100)
    student_father_name = models.CharField(max_length=100)
    student_mother_name = models.CharField(max_length=100)
    student_dob = models.DateField()
    stu_add_date = models.DateField(auto_now_add=True)  # Registration date
    fee_collect_date = models.DateField(null=True, blank=True)
    student_class = models.CharField(max_length=20)
    is_fees = models.BooleanField(default=False, null=True, blank=True)

    def __str__(self):
        return self.student_name

    @property
    def paid_installments_count(self):
        return self.installments.filter(fee_status=True).count()

    def next_fee_date(self):
        return self.stu_add_date + relativedelta(months=self.paid_installments_count + 1)
    
    def get_last_paid_date(self):
        last_installment = self.installment_set.order_by('-paid_date').first()
        return last_installment.paid_date if last_installment else None
    

class Installment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='installments')
    installment_number = models.PositiveIntegerField()
    fee_status = models.BooleanField(default=False)  # True means paid
    installment_date = models.DateField()
    paid_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.student.student_name} - Installment {self.installment_number}"
