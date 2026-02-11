from django.db import models
from django.utils import timezone


class Questions(models.Model):
    qid = models.AutoField(primary_key=True)
    qtext = models.CharField(max_length=250)
    op1 = models.CharField(max_length=250)
    op2 = models.CharField(max_length=250)
    op3 = models.CharField(max_length=250)
    op4 = models.CharField(max_length=250)
    correct_ans = models.CharField(max_length=250)
    subject = models.CharField(max_length=250)
    created_at = models.DateTimeField(default=timezone.now)
    Updated_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'questions'
        verbose_name = 'Question'
        verbose_name_plural = 'Questions'

    def __str__(self):
        return f"Q{self.qid}: {self.qtext[:60]}"

    def save(self, *args, **kwargs):
        self.Updated_at = timezone.now()
        super().save(*args, **kwargs)


class Student_info(models.Model):
    sid = models.AutoField(primary_key=True)
    username = models.CharField(max_length=250, unique=True)
    password = models.CharField(max_length=250)
    created_at = models.DateTimeField(default=timezone.now)
    Updated_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'student_info'
        verbose_name = 'Student'
        verbose_name_plural = 'Students'

    def __str__(self):
        return f"Student: {self.username}"

    def save(self, *args, **kwargs):
        self.Updated_at = timezone.now()
        super().save(*args, **kwargs)


class Result(models.Model):
    rid = models.AutoField(primary_key=True)
    student = models.ForeignKey(Student_info, on_delete=models.CASCADE, db_column='sid')
    total_questions = models.IntegerField(default=0)
    correct_answers = models.IntegerField(default=0)
    wrong_answers = models.IntegerField(default=0)
    score = models.FloatField(default=0.0)
    subject = models.CharField(max_length=250, blank=True, null=True)
    exam_date = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'result'
        verbose_name = 'Result'
        verbose_name_plural = 'Results'

    def __str__(self):
        return f"{self.student.username} - Score: {self.score}"

    @property
    def percentage(self):
        if self.total_questions > 0:
            return round((self.correct_answers / self.total_questions) * 100, 2)
        return 0
