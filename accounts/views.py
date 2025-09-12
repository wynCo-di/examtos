from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.core.exceptions import PermissionDenied
from exams.models import ExamToken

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
    # Check if user is an instructor or admin
    if request.user.role not in ['instructor', 'admin']:
        raise PermissionDenied("You don't have permission to access this page.")
    
    # Get statistics for the dashboard
    from exams.models import Exam
    from testbank.models import Question
    from testspecs.models import TestTemplate
    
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
def profile(request):
    return render(request, 'accounts/profile.html')