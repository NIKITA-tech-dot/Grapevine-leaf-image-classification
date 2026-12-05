"""
URL configuration for grape project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from grape import views as mainview
from users import views as userview
from admins import views as adminview
from django.conf import settings    
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
    #mian views
    path("",  mainview.index , name='index'),
    path("adminlogin/" , mainview.AdminLogin, name='adminlogin'),
    
    
    #User View  Urls
    path('userlogin/' , userview.UserLoginCheck, name='userlogin'),
    path('register/', userview.UserRegisterActions , name='register'),
    path('userhome/' , userview.UserHome , name='userhome'),
    path('traning/', userview.traning , name='traning'),
    path('classification/',userview.predict_wine, name='classification'),
    
    #Admin views Urls
    path('adminhome/' , adminview.AdminHome , name='adminhome'),
    path('registeruser/' , adminview.RegisterUsersView , name='registeruser'),
    path('adminlogincheck/', adminview.AdminLoginCheck , name='adminlogincheck'),
    path('activateuser/', adminview.ActivaUsers , name='activateuser'),
    path('deleteuser/', adminview.DeleteUsers , name='deleteuser'),
    path('blockuser/' , adminview.BlockUsers , name='blockuser'),
    
] + static(settings.MEDIA_URL , document_root=settings.MEDIA_ROOT)
