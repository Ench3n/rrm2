from django.contrib import admin
from .models import Student, Course

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "age", "major")
    list_filter = ("major", "age")
    search_fields = ("name",)

    filter_horizontal = ("courses", )

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("course_id", "course_name", "instructor")
    list_filter = ("instructor",)
    search_fields = ("course_name",)