from django.contrib import admin
from .models import Questions, Student_info, Result


@admin.register(Questions)
class QuestionsAdmin(admin.ModelAdmin):
    list_display = ['qid', 'qtext', 'subject', 'correct_ans', 'created_at']
    list_filter = ['subject']
    search_fields = ['qtext', 'subject']


@admin.register(Student_info)
class StudentInfoAdmin(admin.ModelAdmin):
    list_display = ['sid', 'username', 'created_at']
    search_fields = ['username']


@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = ['rid', 'student', 'subject', 'score', 'total_questions', 'correct_answers', 'exam_date']
    list_filter = ['subject', 'exam_date']
