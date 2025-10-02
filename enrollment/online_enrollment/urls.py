from django.urls import path
from . import views

urlpatterns = [
    path('online_enrollment/', views.members, name='members'),
    path ('student/', views.students, name="students"),
    path('course/', views.courses, name = "courses" ),
    path('enrollment/', views.enrollments, name ="enrollments" ),
    path('schedule/', views.schedules, name = 'schedules'),

]