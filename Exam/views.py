from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from .models import Questions, Student_info, Result


# ============================================================
#                    HOME VIEW
# ============================================================

def home(request):
    total_questions = Questions.objects.count()
    total_students = Student_info.objects.count()
    total_results = Result.objects.count()
    context = {
        'total_questions': total_questions,
        'total_students': total_students,
        'total_results': total_results,
    }
    return render(request, 'home.html', context)


# ============================================================
#               QUESTION OPERATIONS
# ============================================================

def Addquestion(request):
    """Render Add Question standalone page"""
    if request.method == 'POST':
        qtext = request.POST.get('qtext', '').strip()
        op1 = request.POST.get('op1', '').strip()
        op2 = request.POST.get('op2', '').strip()
        op3 = request.POST.get('op3', '').strip()
        op4 = request.POST.get('op4', '').strip()
        correct_ans = request.POST.get('correct_ans', '').strip()
        subject = request.POST.get('subject', '').strip()

        if qtext and op1 and op2 and op3 and op4 and correct_ans and subject:
            Questions.objects.create(
                qtext=qtext, op1=op1, op2=op2,
                op3=op3, op4=op4, correct_ans=correct_ans, subject=subject
            )
            messages.success(request, 'Question added successfully!')
            return redirect('showallquestions')
        else:
            messages.error(request, 'All fields are required!')
    return render(request, 'Question/addquestion.html')


def Viewquestion(request):
    """View a single question by id"""
    qid = request.GET.get('qid') or request.POST.get('qid')
    question = None
    if qid:
        question = get_object_or_404(Questions, qid=qid)
    return render(request, 'Question/viewquestion.html', {'question': question})


def Viewupdatepage(request, qid):
    """Render update question page with existing data"""
    question = get_object_or_404(Questions, qid=qid)
    return render(request, 'Question/updatequestion.html', {'question': question})


def Updatequestion(request):
    """Handle update question form submission"""
    if request.method == 'POST':
        qid = request.POST.get('qid')
        question = get_object_or_404(Questions, qid=qid)
        question.qtext = request.POST.get('qtext', '').strip()
        question.op1 = request.POST.get('op1', '').strip()
        question.op2 = request.POST.get('op2', '').strip()
        question.op3 = request.POST.get('op3', '').strip()
        question.op4 = request.POST.get('op4', '').strip()
        question.correct_ans = request.POST.get('correct_ans', '').strip()
        question.subject = request.POST.get('subject', '').strip()
        question.Updated_at = timezone.now()
        question.save()
        messages.success(request, 'Question updated successfully!')
    return redirect('showallquestions')


def viewdeletequestionpage(request, qid):
    """Render delete question confirmation page"""
    question = get_object_or_404(Questions, qid=qid)
    return render(request, 'Question/deletequestion.html', {'question': question})


def Deletequestion(request):
    """Handle delete question"""
    if request.method == 'POST':
        qid = request.POST.get('qid')
        question = get_object_or_404(Questions, qid=qid)
        question.delete()
        messages.success(request, 'Question deleted successfully!')
    return redirect('showallquestions')


def Addquestioncurd(request):
    """Add question via CURD page"""
    if request.method == 'POST':
        qtext = request.POST.get('qtext', '').strip()
        op1 = request.POST.get('op1', '').strip()
        op2 = request.POST.get('op2', '').strip()
        op3 = request.POST.get('op3', '').strip()
        op4 = request.POST.get('op4', '').strip()
        correct_ans = request.POST.get('correct_ans', '').strip()
        subject = request.POST.get('subject', '').strip()
        if qtext and op1 and op2 and op3 and op4 and correct_ans and subject:
            Questions.objects.create(
                qtext=qtext, op1=op1, op2=op2,
                op3=op3, op4=op4, correct_ans=correct_ans, subject=subject
            )
            messages.success(request, 'Question added!')
    return redirect('viewquestioncurd')


def viewquestioncurd(request):
    """Render CURD page for questions with all questions listed"""
    questions = Questions.objects.all().order_by('-created_at')
    return render(request, 'Question/questioncurd.html', {'questions': questions})


def Updatequestioncurd(request):
    """Update question from CURD page"""
    if request.method == 'POST':
        qid = request.POST.get('qid')
        question = get_object_or_404(Questions, qid=qid)
        question.qtext = request.POST.get('qtext', '').strip()
        question.op1 = request.POST.get('op1', '').strip()
        question.op2 = request.POST.get('op2', '').strip()
        question.op3 = request.POST.get('op3', '').strip()
        question.op4 = request.POST.get('op4', '').strip()
        question.correct_ans = request.POST.get('correct_ans', '').strip()
        question.subject = request.POST.get('subject', '').strip()
        question.Updated_at = timezone.now()
        question.save()
        messages.success(request, 'Question updated!')
    return redirect('viewquestioncurd')


def Deletequestioncurd(request):
    """Delete question from CURD page"""
    if request.method == 'POST':
        qid = request.POST.get('qid')
        get_object_or_404(Questions, qid=qid).delete()
        messages.success(request, 'Question deleted!')
    return redirect('viewquestioncurd')


def Showallquestions(request):
    """Show all questions with optional subject filter"""
    subject_filter = request.GET.get('subject', '')
    subjects = Questions.objects.values_list('subject', flat=True).distinct()
    if subject_filter:
        questions = Questions.objects.filter(subject=subject_filter).order_by('-created_at')
    else:
        questions = Questions.objects.all().order_by('-created_at')
    return render(request, 'Question/showallquestions.html', {
        'questions': questions,
        'subjects': subjects,
        'selected_subject': subject_filter
    })


# ============================================================
#               STUDENT OPERATIONS
# ============================================================

def Addstudent(request):
    """Render Add Student standalone page"""
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        if username and password:
            if Student_info.objects.filter(username=username).exists():
                messages.error(request, 'Username already exists!')
            else:
                Student_info.objects.create(username=username, password=password)
                messages.success(request, 'Student added successfully!')
                return redirect('showallstudent')
        else:
            messages.error(request, 'All fields are required!')
    return render(request, 'Student/addstudent.html')


def Viewstudent(request):
    """View a single student by id"""
    sid = request.GET.get('sid') or request.POST.get('sid')
    student = None
    if sid:
        student = get_object_or_404(Student_info, sid=sid)
    return render(request, 'Student/viewstudent.html', {'student': student})


def Viewupdatestupage(request, sid):
    """Render update student page with existing data"""
    student = get_object_or_404(Student_info, sid=sid)
    return render(request, 'Student/updatestudent.html', {'student': student})


def Updatestudent(request):
    """Handle update student form submission"""
    if request.method == 'POST':
        sid = request.POST.get('sid')
        student = get_object_or_404(Student_info, sid=sid)
        new_username = request.POST.get('username', '').strip()
        new_password = request.POST.get('password', '').strip()
        if new_username and new_password:
            if Student_info.objects.filter(username=new_username).exclude(sid=sid).exists():
                messages.error(request, 'Username already exists!')
                return redirect('viewupdatestupage', sid=sid)
            student.username = new_username
            student.password = new_password
            student.Updated_at = timezone.now()
            student.save()
            messages.success(request, 'Student updated successfully!')
    return redirect('showallstudent')


def viewdeletestudentpage(request, sid):
    """Render delete student confirmation page"""
    student = get_object_or_404(Student_info, sid=sid)
    return render(request, 'Student/deletestudent.html', {'student': student})


def Deletestudent(request):
    """Handle delete student"""
    if request.method == 'POST':
        sid = request.POST.get('sid')
        get_object_or_404(Student_info, sid=sid).delete()
        messages.success(request, 'Student deleted successfully!')
    return redirect('showallstudent')


def Addstudentcurd(request):
    """Add student via CURD page"""
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        if username and password:
            if Student_info.objects.filter(username=username).exists():
                messages.error(request, 'Username already exists!')
            else:
                Student_info.objects.create(username=username, password=password)
                messages.success(request, 'Student added!')
    return redirect('viewstudentcurd')


def viewstudentcurd(request):
    """Render CURD page for students"""
    students = Student_info.objects.all().order_by('-created_at')
    return render(request, 'Student/studentcurd.html', {'students': students})


def Updatestudentcurd(request):
    """Update student from CURD page"""
    if request.method == 'POST':
        sid = request.POST.get('sid')
        student = get_object_or_404(Student_info, sid=sid)
        student.username = request.POST.get('username', '').strip()
        student.password = request.POST.get('password', '').strip()
        student.Updated_at = timezone.now()
        student.save()
        messages.success(request, 'Student updated!')
    return redirect('viewstudentcurd')


def Deletestudentcurd(request):
    """Delete student from CURD page"""
    if request.method == 'POST':
        sid = request.POST.get('sid')
        get_object_or_404(Student_info, sid=sid).delete()
        messages.success(request, 'Student deleted!')
    return redirect('viewstudentcurd')


def Showallstudent(request):
    """Show all students"""
    students = Student_info.objects.all().order_by('-created_at')
    return render(request, 'Student/showallstudent.html', {'students': students})


# ============================================================
#               STUDENT LOGIN / LOGOUT
# ============================================================

def student_login(request):
    """Student login page"""
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        try:
            student = Student_info.objects.get(username=username, password=password)
            request.session['student_id'] = student.sid
            request.session['student_name'] = student.username
            return redirect('starttest')
        except Student_info.DoesNotExist:
            messages.error(request, 'Invalid username or password!')
    return render(request, 'Student/login.html')


def student_logout(request):
    request.session.flush()
    return redirect('student_login')


# ============================================================
#               TEST OPERATIONS
# ============================================================

def Starttest(request):
    """Start or continue the exam"""
    if 'student_id' not in request.session:
        return redirect('student_login')

    subject = request.GET.get('subject', request.session.get('exam_subject', ''))

    if not subject:
        subjects = Questions.objects.values_list('subject', flat=True).distinct()
        return render(request, 'Result/selectsubject.html', {'subjects': subjects})

    # Initialize exam session
    if 'exam_questions' not in request.session or request.session.get('exam_subject') != subject:
        questions = list(Questions.objects.filter(subject=subject).values(
            'qid', 'qtext', 'op1', 'op2', 'op3', 'op4', 'correct_ans', 'subject'
        ))
        if not questions:
            messages.error(request, 'No questions available for this subject!')
            return redirect('starttest')
        request.session['exam_questions'] = questions
        request.session['exam_subject'] = subject
        request.session['current_index'] = 0
        request.session['answers'] = {}

    questions = request.session['exam_questions']
    current_index = request.session.get('current_index', 0)

    if not questions:
        messages.error(request, 'No questions found!')
        return redirect('starttest')

    current_question = questions[current_index]
    total = len(questions)

    options_list = [
        ('op1', 'A', current_question['op1']),
        ('op2', 'B', current_question['op2']),
        ('op3', 'C', current_question['op3']),
        ('op4', 'D', current_question['op4']),
    ]
    context = {
        'question': current_question,
        'current_index': current_index,
        'total': total,
        'question_number': current_index + 1,
        'subject': subject,
        'answered': request.session.get('answers', {}),
        'selected_answer': request.session.get('answers', {}).get(str(current_question['qid']), ''),
        'options_list': options_list,
        'exam_questions': questions,
    }
    return render(request, 'Result/starttest.html', context)


def Nextquestion(request):
    """Move to next question, save current answer"""
    if 'student_id' not in request.session:
        return redirect('student_login')

    if request.method == 'POST':
        qid = request.POST.get('qid')
        selected = request.POST.get('selected_answer', '')
        if qid and selected:
            answers = request.session.get('answers', {})
            answers[str(qid)] = selected
            request.session['answers'] = answers
            request.session.modified = True

        questions = request.session.get('exam_questions', [])
        current_index = request.session.get('current_index', 0)
        if current_index < len(questions) - 1:
            request.session['current_index'] = current_index + 1
            request.session.modified = True

    return redirect('starttest')


def Previousquestion(request):
    """Move to previous question"""
    if 'student_id' not in request.session:
        return redirect('student_login')

    if request.method == 'POST':
        qid = request.POST.get('qid')
        selected = request.POST.get('selected_answer', '')
        if qid and selected:
            answers = request.session.get('answers', {})
            answers[str(qid)] = selected
            request.session['answers'] = answers
            request.session.modified = True

        current_index = request.session.get('current_index', 0)
        if current_index > 0:
            request.session['current_index'] = current_index - 1
            request.session.modified = True

    return redirect('starttest')


def Endtest(request):
    """End exam and calculate score"""
    if 'student_id' not in request.session:
        return redirect('student_login')

    if request.method == 'POST':
        # Save last answer if provided
        qid = request.POST.get('qid')
        selected = request.POST.get('selected_answer', '')
        if qid and selected:
            answers = request.session.get('answers', {})
            answers[str(qid)] = selected
            request.session['answers'] = answers
            request.session.modified = True

    questions = request.session.get('exam_questions', [])
    answers = request.session.get('answers', {})
    student_id = request.session['student_id']
    subject = request.session.get('exam_subject', '')

    # Calculate results
    correct = 0
    wrong = 0
    result_details = []

    for q in questions:
        qid_str = str(q['qid'])
        user_answer = answers.get(qid_str, 'Not Answered')
        is_correct = user_answer == q['correct_ans']
        if is_correct:
            correct += 1
        elif user_answer != 'Not Answered':
            wrong += 1
        result_details.append({
            'qtext': q['qtext'],
            'correct_ans': q['correct_ans'],
            'user_answer': user_answer,
            'is_correct': is_correct,
            'op1': q['op1'],
            'op2': q['op2'],
            'op3': q['op3'],
            'op4': q['op4'],
        })

    total = len(questions)
    score = round((correct / total) * 100, 2) if total > 0 else 0

    # Save result to DB
    student = Student_info.objects.get(sid=student_id)
    result = Result.objects.create(
        student=student,
        total_questions=total,
        correct_answers=correct,
        wrong_answers=wrong,
        score=score,
        subject=subject
    )

    # Clear exam session data
    for key in ['exam_questions', 'current_index', 'answers', 'exam_subject']:
        if key in request.session:
            del request.session[key]
    request.session.modified = True

    context = {
        'student': student,
        'result': result,
        'correct': correct,
        'wrong': wrong,
        'total': total,
        'score': score,
        'subject': subject,
        'result_details': result_details,
    }
    return render(request, 'Result/score.html', context)


def Showallresults(request):
    """Show all exam results"""
    results = Result.objects.all().select_related('student').order_by('-exam_date')
    return render(request, 'Result/showallresults.html', {'results': results})
