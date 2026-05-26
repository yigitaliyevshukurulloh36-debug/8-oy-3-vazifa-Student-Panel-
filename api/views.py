from django.forms.models import model_to_dict

from rest_framework.views import APIView

from .models import Course, Student
from rest_framework.request import Request
from rest_framework.response import Response


class CourseAPIView(APIView):
    def get(self, request: Request, pk: int = None):
        if not pk:
            courses = Course.objects.all()
            course_list = []
            for course in courses:
                course_list.append(
                    {
                        'id': course.pk,
                        'name': course.name,
                        'price': course.price,
                        'duration': course.duration
                    }
                )
            return Response(course_list)
        else:
            course = Course.objects.get(pk=pk)
            return Response(model_to_dict(course))

class StudentAPIView(APIView):
    def get(self, request: Request, pk: int = None):
        if not pk:
            students = Student.objects.all()
            student_list = []
            for student in students:
                student_list.append({
                    'pk': student.pk,
                    'name': student.name,
                    'image': student.image.url if student.image else None,
                })
            return Response(student_list)
        else:
            student = Student.objects.get(pk=pk)
            return Response({
                    'pk': student.pk,
                    'name': student.name,
                    'image': student.image.url if student.image else None,
                })