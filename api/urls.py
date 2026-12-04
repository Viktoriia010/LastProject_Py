from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views


urlpatterns = [
    path('students/', views.StudentListView.as_view()),
    path('students/<uuid:id>/', views.StudentView.as_view()),
    path('students/<uuid:id>/courses/', views.StudentCoursesView.as_view()),
    path('teachers/', views.TeacherListView.as_view()),
    path('teachers/<uuid:id>/', views.TeacherView.as_view()),
    path('teachers/<uuid:id>/courses/', views.TeacherCoursesView.as_view()),
    path('departments/', views.DepartmentListView.as_view()),
    path('departments/<uuid:id>/', views.DepartmentView.as_view()),
    path('departments/<uuid:id>/teachers/', views.DepartmentTeachersView.as_view()),
    path('courses/', views.CourseListView.as_view()),
    path('courses/<uuid:id>/', views.CourseView.as_view()),
    path('courses/<uuid:id>/students/', views.CourseStudentsView.as_view()),
    path('enrollments/', views.EnrollmentListView.as_view()),
    path('enrollments/<uuid:id>/', views.EnrollmentView.as_view()),
]
