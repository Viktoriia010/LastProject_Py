from django.contrib import admin

from api.models import Student, Teacher, Department, Course, Enrollment

# Register your models here.

admin.site.register(Student)
admin.site.register(Teacher)
admin.site.register(Department)
admin.site.register(Course)
admin.site.register(Enrollment)