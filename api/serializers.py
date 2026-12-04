from rest_framework import serializers

from api.models import Student, Department, Enrollment, Course, Teacher


class StudentModelSerializer(serializers.ModelSerializer):

    class Meta:
        model = Student
        fields = "__all__"

    def validate_email(self, value):
        if Student.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "This email is already registered"
            )
        return value


class DepartmentModelSerializer(serializers.ModelSerializer):

    class Meta:
        model = Department
        fields = "__all__"

    def validate_name(self, value):
        if Department.objects.filter(name=value).exists():
            raise serializers.ValidationError(
                "This department already exists"
            )
        return value


class TeacherModelSerializer(serializers.ModelSerializer):

    class Meta:
        model = Teacher
        fields = "__all__"

    def validate_email(self, value):
        if Teacher.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "This email is already registered"
            )
        return value

    def validate_experience(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "Experience cannot be negative"
            )
        return value


class CourseModelSerializer(serializers.ModelSerializer):

    class Meta:
        model = Course
        fields = "__all__"

    def validate_credits(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Credits must be greater than 0"
            )
        return value


class EnrollmentModelSerializer(serializers.ModelSerializer):

    class Meta:
        model = Enrollment
        fields = "__all__"

    def validate_grade(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError(
                "Grade must be between 0 and 100"
            )
        return value

#
#
# class DepartmentSerializer(serializers.Serializer):
#     departmentId = serializers.UUIDField(
#         source="id",
#         read_only=True,
#         required=False
#     )
#     name = serializers.CharField(max_length=255)
#     description = serializers.CharField(
#         required=False,
#         allow_null=True,
#         allow_blank=True
#     )
#     building = serializers.CharField(max_length=100)
#
#     def validate_name(self, value):
#         if Department.objects.filter(name=value).exists():
#             raise serializers.ValidationError(
#                 "This department already exists"
#             )
#         return value
#
#     def create(self, validated_data):
#         print("Validate data:", validated_data)
#         return Department.objects.create(**validated_data)



#
# class StudentSerializer(serializers.Serializer):
#     studentId = serializers.UUIDField(source='id',
#                                       read_only=True,
#                                       required=False)
#     first_name = serializers.CharField(max_length=100)
#     last_name = serializers.CharField(max_length=100)
#     email = serializers.EmailField()
#     date_of_birth = serializers.DateField()
#     enrollment_date = serializers.DateField()
#
#     def validate_email(self, value):
#         if Student.objects.filter(email=value).exists():
#             raise serializers.ValidationError(
#                 "This email is already registered"
#             )
#         return value
#
#
#     def create(self, validated_data):
#         print("Validate data: ", validated_data)
#         return Student.objects.create(**validated_data)
#

