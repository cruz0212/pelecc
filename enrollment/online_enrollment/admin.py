from django.contrib import admin
from .models import Student, Course, Enrollment, Subject, Class_schedule

admin.site.register(Student)
admin.site.register(Course)
admin.site.register(Enrollment)
admin.site.register(Subject)
admin.site.register(Class_schedule)
# Register your models here.
