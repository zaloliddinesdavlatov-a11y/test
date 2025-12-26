from django.db import models

class Education(models.Model):
    teacher_full_name = models.CharField(max_length=255)
    teacher_bio = models.TextField()
    teacher_created_at = models.DateTimeField(auto_now_add=True)
    course_title = models.CharField(max_length=255)
    course_description = models.TextField()
    course_price = models.DecimalField(max_digits=10, decimal_places=2)
    lesson_title = models.CharField(max_length=255)
    lesson_video_url = models.URLField()
    lesson_duration = models.IntegerField(help_text="Duration in minutes")
    student_full_name = models.CharField(max_length=255)
    student_email = models.EmailField(unique=True)
    enrolled_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_full_name} - {self.course_title}"
