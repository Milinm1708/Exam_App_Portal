from django.urls import path
from . import views

urlpatterns = [

    # Home
    path('', views.home, name='home'),

    # ---- Question URLs ----
    path('question/add/', views.Addquestion, name='addquestion'),
    path('question/view/', views.Viewquestion, name='viewquestion'),
    path('question/update/', views.Updatequestion, name='updatequestion'),
    path('question/update/<int:qid>/', views.Viewupdatepage, name='viewupdatepage'),
    path('question/delete/', views.Deletequestion, name='deletequestion'),
    path('question/delete/<int:qid>/', views.viewdeletequestionpage, name='viewdeletequestionpage'),
    path('question/curd/', views.viewquestioncurd, name='viewquestioncurd'),
    path('question/curd/add/', views.Addquestioncurd, name='addquestioncurd'),
    path('question/curd/update/', views.Updatequestioncurd, name='updatequestioncurd'),
    path('question/curd/delete/', views.Deletequestioncurd, name='deletequestioncurd'),
    path('question/all/', views.Showallquestions, name='showallquestions'),

    # ---- Student URLs ----
    path('student/add/', views.Addstudent, name='addstudent'),
    path('student/view/', views.Viewstudent, name='viewstudent'),
    path('student/update/', views.Updatestudent, name='updatestudent'),
    path('student/update/<int:sid>/', views.Viewupdatestupage, name='viewupdatestupage'),
    path('student/delete/', views.Deletestudent, name='deletestudent'),
    path('student/delete/<int:sid>/', views.viewdeletestudentpage, name='viewdeletestudentpage'),
    path('student/curd/', views.viewstudentcurd, name='viewstudentcurd'),
    path('student/curd/add/', views.Addstudentcurd, name='addstudentcurd'),
    path('student/curd/update/', views.Updatestudentcurd, name='updatestudentcurd'),
    path('student/curd/delete/', views.Deletestudentcurd, name='deletestudentcurd'),
    path('student/all/', views.Showallstudent, name='showallstudent'),

    # ---- Auth URLs ----
    path('login/', views.student_login, name='student_login'),
    path('logout/', views.student_logout, name='student_logout'),

    # ---- Test / Result URLs ----
    path('test/start/', views.Starttest, name='starttest'),
    path('test/next/', views.Nextquestion, name='nextquestion'),
    path('test/previous/', views.Previousquestion, name='previousquestion'),
    path('test/end/', views.Endtest, name='endtest'),
    path('results/', views.Showallresults, name='showallresults'),
]
