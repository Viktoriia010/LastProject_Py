from django.core.exceptions import ObjectDoesNotExist
from django.shortcuts import render
from rest_framework import status
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from api.models import Student, Department, Teacher, Course, Enrollment
from api.serializers import StudentModelSerializer, DepartmentModelSerializer, TeacherModelSerializer, \
    CourseModelSerializer, EnrollmentModelSerializer


# Create your views here.

class StudentView(APIView):
    def get(self, request:Request, id):
        try:
            student = Student.objects.get(id=id)
            return Response({
                "status": status.HTTP_200_OK,
                "message":"Ok",
                "data":StudentModelSerializer(student).data
            }, status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({
                "status":status.HTTP_404_NOT_FOUND,
                "message":"Student not found",
                "data":None
            }, status.HTTP_404_NOT_FOUND)

    def put(self, request: Request, id):
        try:
            student = Student.objects.get(id=id)
        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Student not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

        serializer = StudentModelSerializer(
            student,
            data=request.data
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Student successfully updated",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    def patch(self, request: Request, id):
        try:
            student = Student.objects.get(id=id)
        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Student not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

        serializer = StudentModelSerializer(
            student,
            data=request.data,
            partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Student successfully updated",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    def delete(self, request: Request, id):
        try:
            student = Student.objects.get(id=id)
            student.delete()

            return Response({
                "status": status.HTTP_200_OK,
                "message": "Student successfully deleted",
                "data": None
            }, status=status.HTTP_200_OK)

        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Student not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)


class StudentListView(APIView):
    def get(self, request: Request):
        students = Student.objects.all()
        ser_stud = StudentModelSerializer(students, many=True)
        return Response(ser_stud.data, status=status.HTTP_200_OK)

    def post(self, request: Request):
        serializer = StudentModelSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({
            'status': status.HTTP_201_CREATED,
            "message": "Student successfully was created",
            'data': serializer.data
        }, status=status.HTTP_201_CREATED)




class DepartmentView(APIView):

    def get(self, request: Request, id):
        try:
            department = Department.objects.get(id=id)

            return Response({
                "status": status.HTTP_200_OK,
                "message": "Ok",
                "data": DepartmentModelSerializer(department).data
            }, status=status.HTTP_200_OK)

        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Department not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

    def put(self, request: Request, id):
        try:
            department = Department.objects.get(id=id)
        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Department not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

        serializer = DepartmentModelSerializer(
            department,
            data=request.data
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Department successfully updated",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    def patch(self, request: Request, id):
        try:
            department = Department.objects.get(id=id)
        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Department not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

        serializer = DepartmentModelSerializer(
            department,
            data=request.data,
            partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Department successfully updated",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    def delete(self, request: Request, id):
        try:
            department = Department.objects.get(id=id)
            department.delete()

            return Response({
                "status": status.HTTP_200_OK,
                "message": "Department successfully deleted",
                "data": None
            }, status=status.HTTP_200_OK)

        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Department not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)


class DepartmentListView(APIView):

    def get(self, request: Request):
        departments = Department.objects.all()
        ser_dep = DepartmentModelSerializer(departments, many=True)

        return Response(
            ser_dep.data,
            status=status.HTTP_200_OK
        )

    def post(self, request: Request):
        serializer = DepartmentModelSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            "status": status.HTTP_201_CREATED,
            "message": "Department successfully was created",
            "data": serializer.data
        }, status=status.HTTP_201_CREATED)


class TeacherView(APIView):

    def get(self, request: Request, id):
        try:
            teacher = Teacher.objects.get(id=id)

            return Response({
                "status": status.HTTP_200_OK,
                "message": "Ok",
                "data": TeacherModelSerializer(teacher).data
            }, status=status.HTTP_200_OK)

        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Teacher not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

    def put(self, request: Request, id):
        try:
            teacher = Teacher.objects.get(id=id)
        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Teacher not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

        serializer = TeacherModelSerializer(
            teacher,
            data=request.data
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Teacher successfully updated",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    def patch(self, request: Request, id):
        try:
            teacher = Teacher.objects.get(id=id)
        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Teacher not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

        serializer = TeacherModelSerializer(
            teacher,
            data=request.data,
            partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Teacher successfully updated",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    def delete(self, request: Request, id):
        try:
            teacher = Teacher.objects.get(id=id)
            teacher.delete()

            return Response({
                "status": status.HTTP_200_OK,
                "message": "Teacher successfully deleted",
                "data": None
            }, status=status.HTTP_200_OK)

        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Teacher not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)


class TeacherListView(APIView):

    def get(self, request: Request):
        teachers = Teacher.objects.all()
        ser_teacher = TeacherModelSerializer(teachers, many=True)

        return Response(
            ser_teacher.data,
            status=status.HTTP_200_OK
        )

    def post(self, request: Request):
        serializer = TeacherModelSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            "status": status.HTTP_201_CREATED,
            "message": "Teacher successfully was created",
            "data": serializer.data
        }, status=status.HTTP_201_CREATED)


class CourseView(APIView):

    def get(self, request: Request, id):
        try:
            course = Course.objects.get(id=id)

            return Response({
                "status": status.HTTP_200_OK,
                "message": "Ok",
                "data": CourseModelSerializer(course).data
            }, status=status.HTTP_200_OK)

        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Course not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

    def put(self, request: Request, id):
        try:
            course = Course.objects.get(id=id)
        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Course not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

        serializer = CourseModelSerializer(
            course,
            data=request.data
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Course successfully updated",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    def patch(self, request: Request, id):
        try:
            course = Course.objects.get(id=id)
        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Course not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

        serializer = CourseModelSerializer(
            course,
            data=request.data,
            partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Course successfully updated",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    def delete(self, request: Request, id):
        try:
            course = Course.objects.get(id=id)
            course.delete()

            return Response({
                "status": status.HTTP_200_OK,
                "message": "Course successfully deleted",
                "data": None
            }, status=status.HTTP_200_OK)

        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Course not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

class CourseListView(APIView):
    def get(self, request: Request):
        courses = Course.objects.all()

        department_id = request.query_params.get("department")
        search = request.query_params.get("search")

        if department_id:
            courses = courses.filter(
                department_id=department_id
            )

        if search:
            courses = courses.filter(
                name__icontains=search
            )

        serializer = CourseModelSerializer(
            courses,
            many=True
        )

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Courses",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    def post(self, request: Request):
        serializer = CourseModelSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            "status": status.HTTP_201_CREATED,
            "message": "Course successfully was created",
            "data": serializer.data
        }, status=status.HTTP_201_CREATED)

class EnrollmentView(APIView):

    def get(self, request: Request, id):
        try:
            enrollment = Enrollment.objects.get(id=id)

            return Response({
                "status": status.HTTP_200_OK,
                "message": "Ok",
                "data": EnrollmentModelSerializer(enrollment).data
            }, status=status.HTTP_200_OK)

        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Enrollment not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)


    def patch(self, request: Request, id):
        try:
            enrollment = Enrollment.objects.get(id=id)
        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Enrollment not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

        serializer = EnrollmentModelSerializer(
            enrollment,
            data=request.data,
            partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Enrollment successfully updated",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    def delete(self, request: Request, id):
        try:
            enrollment = Enrollment.objects.get(id=id)
            enrollment.delete()

            return Response({
                "status": status.HTTP_200_OK,
                "message": "Enrollment successfully deleted",
                "data": None
            }, status=status.HTTP_200_OK)

        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Enrollment not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

class EnrollmentListView(APIView):

    def get(self, request: Request):
        enrollments = Enrollment.objects.all()
        ser_enrollment = EnrollmentModelSerializer(
            enrollments,
            many=True
        )

        return Response(
            ser_enrollment.data,
            status=status.HTTP_200_OK
        )

    def post(self, request: Request):
        serializer = EnrollmentModelSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            "status": status.HTTP_201_CREATED,
            "message": "Enrollment successfully was created",
            "data": serializer.data
        }, status=status.HTTP_201_CREATED)


class StudentCoursesView(APIView):

    def get(self, request: Request, id):
        try:
            student = Student.objects.get(id=id)
        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Student not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

        enrollments = Enrollment.objects.filter(student=student)

        serializer = EnrollmentModelSerializer(
            enrollments,
            many=True
        )

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Student courses",
            "data": serializer.data
        }, status=status.HTTP_200_OK)


class TeacherCoursesView(APIView):

    def get(self, request: Request, id):
        try:
            teacher = Teacher.objects.get(id=id)
        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Teacher not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

        courses = Course.objects.filter(teacher=teacher)

        serializer = CourseModelSerializer(
            courses,
            many=True
        )

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Teacher courses",
            "data": serializer.data
        }, status=status.HTTP_200_OK)


class DepartmentTeachersView(APIView):

    def get(self, request: Request, id):
        try:
            department = Department.objects.get(id=id)
        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Department not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

        teachers = Teacher.objects.filter(department=department)

        serializer = TeacherModelSerializer(
            teachers,
            many=True
        )

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Department teachers",
            "data": serializer.data
        }, status=status.HTTP_200_OK)


class CourseStudentsView(APIView):

    def get(self, request: Request, id):
        try:
            course = Course.objects.get(id=id)
        except ObjectDoesNotExist:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Course not found",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)

        enrollments = Enrollment.objects.filter(course=course)

        serializer = EnrollmentModelSerializer(
            enrollments,
            many=True
        )

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Course students",
            "data": serializer.data
        }, status=status.HTTP_200_OK)