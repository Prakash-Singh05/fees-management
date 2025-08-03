from django.urls import path
from . import views

urlpatterns = [
    path('add-students/', views.add_stu_view, name="add_stu"),
    path('view-student/', views.view_stu_view, name="View_stu"),
    path('user-accounts/', views.user_acc_view, name="user_acc"),
    path('student-detail/<int:stu_id>/', views.stu_detail, name="stu_detail"),
    path('collect-student-fees/<int:stu_id>/', views.stu_fees, name="stu_fees"),
    path('edit-student/<int:stu_id>/', views.edit_stu, name="edit_stu"),
    path('delete-student/<int:stu_id>/', views.stu_delete, name="stu_delete"),
    path('edit-user/<int:stu_id>/', views.edit_user, name="edit_user"),
    path('delete-user/<int:stu_id>/', views.delete_user, name="delete_user"),
]