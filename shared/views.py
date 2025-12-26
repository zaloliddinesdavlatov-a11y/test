from django.shortcuts import render

# Create your views here.
from rest_framework import generics

from .serializers import EducationSerializer
from .models import Education





class TeacherListAPIView(generics.ListAPIView):
    queryset = Education.objects.all()
    serializer_class = EducationSerializer


class CourseCreateAPIView(generics.CreateAPIView):
    queryset = Education.objects.all()
    serializer_class = EducationSerializer



class LessonUpdateAPIView(generics.UpdateAPIView):
    queryset = Education.objects.all()
    serializer_class = EducationSerializer



class StudentDeleteAPIView(generics.DestroyAPIView):
    queryset = Education.objects.all()
    serializer_class = EducationSerializer



class EnrollmentDetailAPIView(generics.RetrieveAPIView):
    queryset = Education.objects.all()
    serializer_class = EducationSerializer