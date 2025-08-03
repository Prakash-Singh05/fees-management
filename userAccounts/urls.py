from django.conf import settings
from django.conf.urls.static import static
from django.urls import  path

from . import views

urlpatterns = [
    path('registration/',views.register,name="register"),
    path('login/',views.login_view,name="login"),
    path('dashboard/',views.dashboard,name="dashboard"),
    path('logout/',views.logout,name="logout"),
    ]