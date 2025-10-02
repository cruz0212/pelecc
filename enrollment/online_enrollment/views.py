from django.shortcuts import render, redirect   
from  .models import Student, Enrollment, Course, Subject, Class_schedule

def home(request):
    return render(request, 'home.html')


def student(request):
    students = Student.objects.all()
    return render(request, 'student.html', {'students': students })

def course(Request):
    courses = Course.objects.all()
    return render(Request,'course.html', {'courses': course})

def subject(request):
    subjects = Subject.objects.all()
    return render(request, 'subject.html', {'subjects': subjects})

def schedule(request):
    schedules = Class_schedule.objects.all()
    return render(request,'class_schedule.html', {'schedules': schedules})

def enrollment(request):
    enrollments = Enrollment.objects.all()
    return render(request, 'enrollment.html', {'enrollments': enrollments})
