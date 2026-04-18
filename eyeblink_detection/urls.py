"""eyeblink_detection URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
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
from . import views
from django.conf.urls import url
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',views.first, name='first'),
    path('index',views.index, name='index'),
    path('reg/',views.reg, name='reg'),
    path('reg/addreg',views.addreg, name='addreg'),
    path('login/',views.login, name='login'),
    path('login/addlogin',views.addlogin, name='addlogin'),
    path('logout/',views.logout, name='logout'),
    path('viewuser/',views.viewuser, name='viewuser'),
    path('delete_user/<int:user_id>/', views.delete_user, name='delete_user'),
    path('block_user/<int:user_id>/', views.block_user, name='block_user'),
    path('unblock_user/<int:user_id>/', views.unblock_user, name='unblock_user'),
    path('add_patient/', views.add_patient, name='add_patient'),
    path('view_patients/', views.view_patients, name='view_patients'),
    path('eye_blink_detection/<int:patient_id>/', views.eye_blink_detection, name='eye_blink_detection'),
    path('view_activity_logs/', views.view_activity_logs, name='view_activity_logs'),
    path('launch_app/',views.launch_app, name='launch_app'),
    path('admin/', admin.site.urls),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
