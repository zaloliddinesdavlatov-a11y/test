from django.urls import path
from .views import TeacherListAPIView,CourseCreateAPIView,LessonUpdateAPIView,StudentDeleteAPIView,EnrollmentDetailAPIView

urlpatterns = [
    path('techer/', TeacherListAPIView.as_view()),
    path('courses/create/', CourseCreateAPIView.as_view()),
    path('lessons/<int:pk>/edit/', LessonUpdateAPIView.as_view()),
    path('students/<int:pk>/delete/', StudentDeleteAPIView.as_view()),
    path('enrollments/<int:pk>/', EnrollmentDetailAPIView.as_view()),
]