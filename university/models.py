from django.db import models

class Course(models.Model):
    course_id = models.AutoField(primary_key=True)
    course_name = models.CharField(max_length=100)
    instructor = models.CharField(max_length=100)

    def __str__(self):
        return self.course_name
    
    class Meta:
        verbose_name = "курсик"
        verbose_name_plural = "курсики"

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    major = models.CharField(max_length=100)

    courses = models.ManyToManyField(Course, related_name="students", verbose_name="курси")

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Студентик"
        verbose_name_plural = "Студентики"

