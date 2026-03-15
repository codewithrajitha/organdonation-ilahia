"""
URL configuration for organdonation project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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

from myapp import views

urlpatterns = [
    path('index/',views.index),
    path('login_page/',views.login_page),
    path('admin_home/',views.admin_home),
    path('hospital_index/',views.hospital_index),
    path('login_post/',views.login_post),
    path('admin_change_password/',views.admin_change_password),
    path('admin_changepassword_post/',views.admin_changepassword_post),
    path('admin_verify_hospital/',views.admin_verify_hospital),
    path('approve_hospital/<id>',views.approve_hospital),
    path('reject_hospital/<id>',views.reject_hospital),
    path('admin_view_user/',views.admin_view_user),
    path('admin_view_complaint/',views.admin_view_complaint),
    path('admin_reply/<id>',views.admin_reply),
    path('reply_post/<id>',views.reply_post),


  #-----------------------HOSPITAL-----------------------------------#
    path('hospital_register/',views.hospital_register),
    path('hospital_register_post/',views.hospital_register_post),
    path('hospital_change_password/',views.hospital_change_password),
    path('hospital_change_password_post/',views.hospital_change_password_post),
    path('hospital_add_details/',views.hospital_add_details),
    path('add_organ_details_post/',views.add_organ_details_post),
    path('hospital_edit_details/',views.hospital_edit_details),
    path('hospital_edit_details/<id>',views.hospital_edit_details),
    path('hospital_delete_details/',views.hospital_delete_details),
    path('hospital_delete_details/<id>',views.hospital_delete_details),
    path('hospital_view_details/',views.hospital_view_details),
    # path('hospital_add_post/',views.hospital_add_post),
    path('hospital_view_post/',views.hospital_view_post),
    path('reject_donation/<id>',views.reject_donation),
    path('approve_donation/<id>',views.approve_donation),
    path('hospital_view_request/',views.hospital_view_request),
    # path('hospital_send_request/',views.hospital_send_request),
    path('hospital_edit_details_post/<id>',views.hospital_edit_details_post),
    path('accept_organ_request/<id>',views.accept_organ_request),
    path('reject_organ_request/<id>',views.reject_organ_request),

#----------------------------------USER--------------------------------------------------------------------------------#
    # path('android_login/',views.android_login),
    # path('registartion_andriod/',views.registartion_andriod),
    # path('android_view_profile/',views.android_view_profile),
    # path('android_view_profile/',views.android_view_profile),
#----------------------------------------------------------------------------------------------------------------------#
path('user_home/',views.user_home),
path('user_register/',views.user_register),
path('user_register_post/',views.user_register_post),
path('user_view_profile/',views.user_view_profile),
path('user_view_hospital/',views.user_view_hospital),
path('user_donation/<id>',views.user_donation),
path('user_organ_donation_post/',views.user_organ_donation_post),
path('user_donation_request/<id>',views.user_donation_request),
path('user_donation_request_post/',views.user_donation_request_post),
path('user_view_status/',views.user_view_status),
path('user_view_my_donations/',views.user_view_my_donations),
#--------------------------------------------------------------#
path('user_complaint_get/',views.user_complaint_get),
#---------------------------------------------------------------#
path('user_complaint/',views.user_complaint),
path('user_view_reply/',views.user_view_reply),
path('logout_all/',views.logout_all),
path('user_view_hospital_organs/<hospital_id>',views.user_view_hospital_organs),


]
#----------------------------------USER MODULE-------------------------------------------------------------------------#

