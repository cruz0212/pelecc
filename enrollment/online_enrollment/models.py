from django.db import models

# Create your models here.
class Student(models.Model):
    student_ID = models.CharField(max_length=100)
    fullname = models.CharField(max_length=100)
    contact = models.IntegerField()
    email = models.EmailField()
    age = models.IntegerField()

    def __str__(self):
        return self.fullname

class Enrollment(models.Model):
    studentID = models.CharField(max_length=100)
    enrollmentID = models.CharField(max_length=100)
    courseId = models.CharField(max_length=100)
    enrollmentDate = models.DateField()
    status = models.CharField(max_length=100)

    def __str__(self):
        return self.studentID

class Course(models.Model):
    course = models.CharField(max_length=100)
    units = models.IntegerField()
    course_code = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    courseID = models.CharField(max_length=100)

    def __str__(self):
        return self.course

class Subject(models.Model):
    subjectID = models.CharField(max_length=100)
    subject_name = models.CharField(max_length=100)
    units = models.IntegerField()
    semester = models.IntegerField()
    subject_code = models.CharField(max_length=100)

    def __str__(self):
        return self.subject_name

class Class_schedule(models.Model):
    scheduleID = models.CharField(max_length=100)
    room_number = models.CharField(max_length=100)
    instructorID = models.CharField(max_length=100)
    subjectID = models.CharField(max_length=100)
    daytime = models.TimeField()

    def __str__(self):
        return self.scheduleID

