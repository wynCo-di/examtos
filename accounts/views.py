from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.core.exceptions import PermissionDenied
from django.db.models import Count
from exams.models import ExamToken, Exam, ExamAttempt
from testbank.models import Question
from testspecs.models import TestTemplate
from accounts.models import User

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.info(request, f"You are now logged in as {username}.")
                # Redirect based on user role
                if user.role == 'student':
                    return redirect('exams:student_dashboard')
                elif user.role == 'instructor':
                    return redirect('accounts:instructor_dashboard')
                elif user.role == 'admin':
                    return redirect('accounts:admin_dashboard')
                else:
                    return redirect('accounts:dashboard')
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    
    return render(request, 'accounts/login.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('home')

@login_required
def dashboard(request):
    """Generic dashboard that redirects to role-specific dashboard"""
    if request.user.role == 'student':
        return redirect('exams:student_dashboard')
    elif request.user.role == 'instructor':
        return redirect('accounts:instructor_dashboard')
    elif request.user.role == 'admin':
        return redirect('accounts:admin_dashboard')
    else:
        raise PermissionDenied("You don't have permission to access this page.")

@login_required
def instructor_dashboard(request):
    """Instructor-specific dashboard"""
    if request.user.role not in ['instructor', 'admin']:
        raise PermissionDenied("You don't have permission to access this page.")

    # Get statistics for the instructor dashboard
    questions_count = Question.objects.filter(created_by=request.user).count()
    templates_count = TestTemplate.objects.filter(created_by=request.user).count()
    exams_count = Exam.objects.filter(created_by=request.user).count()
    tokens_count = ExamToken.objects.filter(exam__created_by=request.user).count()

    return render(request, 'dashboard.html', {
        'questions_count': questions_count,
        'templates_count': templates_count,
        'exams_count': exams_count,
        'tokens_count': tokens_count
    })

@login_required
def admin_dashboard(request):
    """Admin-specific dashboard with system-wide statistics"""
    if request.user.role != 'admin':
        raise PermissionDenied("You don't have permission to access this page.")

    # Get system-wide statistics
    total_users = User.objects.count()
    total_instructors = User.objects.filter(role='instructor').count()
    total_students = User.objects.filter(role='student').count()
    total_questions = Question.objects.count()
    total_templates = TestTemplate.objects.count()
    total_exams = Exam.objects.count()
    total_attempts = ExamAttempt.objects.count()

    return render(request, 'admin_dashboard.html', {
        'total_users': total_users,
        'total_instructors': total_instructors,
        'total_students': total_students,
        'total_questions': total_questions,
        'total_templates': total_templates,
        'total_exams': total_exams,
        'total_attempts': total_attempts
    })

@login_required
def profile(request):
    context = {}

    # Calculate different stats based on user role
    if request.user.role in ['instructor', 'admin']:
        # For instructors and admins, show tokens they created
        context['tokens_count'] = ExamToken.objects.filter(exam__created_by=request.user).count()
        context['exams_count'] = Exam.objects.filter(created_by=request.user).count()
        context['questions_count'] = Question.objects.filter(created_by=request.user).count()
        context['templates_count'] = TestTemplate.objects.filter(created_by=request.user).count()
    elif request.user.role == 'student':
        # For students, show their exam attempts and tokens used
        context['attempts_count'] = ExamAttempt.objects.filter(student=request.user).count()
        context['tokens_used_count'] = ExamToken.objects.filter(student=request.user, is_used=True).count()
        context['available_tokens_count'] = ExamToken.objects.filter(student=request.user, is_used=False).count()

    # Choose the appropriate template based on user role
    if request.user.role == 'student':
        template_name = 'accounts/profile_student.html'
    elif request.user.role == 'admin':
        template_name = 'accounts/profile_admin.html'
    else:
        template_name = 'accounts/profile_instructor.html'

    return render(request, template_name, context)

@login_required
def settings(request):
    return render(request, 'accounts/settings.html')