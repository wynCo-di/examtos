from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db.models import Avg
import json
from .models import Exam, ExamToken, ExamAttempt, AttemptItem
from testspecs.models import TestTemplate, SpecificationCell
from accounts.models import User
from testbank.models import Question, Topic, BloomLevel

@login_required
def generate_exam_page(request):
    """Render the exam generation page"""
    templates = TestTemplate.objects.filter(created_by=request.user)
    recent_exams = Exam.objects.filter(created_by=request.user)[:5]  # Last 5 exams
    return render(request, 'exams/generate_exam.html', {
        'templates': templates,
        'recent_exams': recent_exams
    })

@login_required
def generate_exam(request):
    if request.method == 'POST':
        try:
            template_id = request.POST.get('template_id')
            title = request.POST.get('title')
            description = request.POST.get('description', '')
            
            # Get the template
            template = get_object_or_404(TestTemplate, id=template_id, created_by=request.user)
            
            # Create the exam
            exam = Exam.objects.create(
                title=title,
                description=description,
                template=template,
                created_by=request.user
            )
            
            messages.success(request, f'Exam "{exam.title}" generated successfully!')
            return redirect('exams:generate_exam')
            
        except Exception as e:
            messages.error(request, f'Error generating exam: {str(e)}')
            return redirect('exams:generate_exam')
    
    # For GET requests, show the form
    templates = TestTemplate.objects.filter(created_by=request.user)
    recent_exams = Exam.objects.filter(created_by=request.user)[:5]  # Last 5 exams
    return render(request, 'exams/generate_exam.html', {
        'templates': templates,
        'recent_exams': recent_exams
    })

@login_required
def validate_template_for_generation(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            template_id = data.get('template_id')
            
            # Get the template
            template = get_object_or_404(TestTemplate, id=template_id, created_by=request.user)
            
            # Check if template has specification cells
            spec_cells = template.specification_cells.all()
            if not spec_cells.exists():
                return JsonResponse({'valid': False, 'error': 'Template has no specification cells'}, status=200)
            
            # Validate that there are enough questions for each cell
            validation_results = []
            is_valid = True
            
            for cell in spec_cells:
                # Count available questions for this cell
                question_count = cell.topic.questions.filter(
                    bloom_level=cell.bloom_level,
                    created_by=request.user
                ).count()
                
                if question_count < cell.question_count:
                    is_valid = False
                    validation_results.append({
                        'topic': cell.topic.name,
                        'bloom_level': cell.bloom_level.name,
                        'required': cell.question_count,
                        'available': question_count,
                        'status': 'insufficient'
                    })
                else:
                    validation_results.append({
                        'topic': cell.topic.name,
                        'bloom_level': cell.bloom_level.name,
                        'required': cell.question_count,
                        'available': question_count,
                        'status': 'sufficient'
                    })
            
            return JsonResponse({
                'valid': is_valid,
                'template_id': template_id,
                'validation_results': validation_results
            }, status=200)
            
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def generate_tokens(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            exam_id = data.get('exam_id')
            students_data = data.get('students', [])
            expires_in_hours = data.get('expires_in_hours', 24)
            
            # Get the exam
            try:
                exam = Exam.objects.get(id=exam_id)
            except Exam.DoesNotExist:
                return JsonResponse({'error': 'Exam not found'}, status=404)
            
            # Generate tokens for each student
            tokens = []
            import uuid
            from datetime import datetime, timedelta
            
            for student_data in students_data:
                student_id = student_data.get('id')
                try:
                    student = User.objects.get(id=student_id)
                except User.DoesNotExist:
                    continue  # Skip if student not found
                
                # Generate unique token
                token_str = str(uuid.uuid4())
                
                # Calculate expiration time
                expires_at = datetime.now() + timedelta(hours=expires_in_hours)
                
                # Create token
                token = ExamToken.objects.create(
                    exam=exam,
                    student=student,
                    token=token_str,
                    expires_at=expires_at
                )
                
                tokens.append({
                    'token': token.token,
                    'student_id': student.id,
                    'expires_at': token.expires_at.isoformat()
                })
            
            return JsonResponse({
                'exam_id': exam_id,
                'tokens': tokens
            }, status=201)
            
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def validate_template_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            template_id = data.get('template_id')
            
            # Get the template
            try:
                template = TestTemplate.objects.get(id=template_id)
            except TestTemplate.DoesNotExist:
                return JsonResponse({'valid': False, 'error': 'Template not found'}, status=404)
            
            # Check if template has specification cells
            spec_cells = template.specification_cells.all()
            if not spec_cells.exists():
                return JsonResponse({'valid': False, 'error': 'Template has no specification cells'}, status=200)
            
            # Validate that there are enough questions for each cell
            validation_results = []
            is_valid = True
            
            for cell in spec_cells:
                # Count available questions for this cell
                question_count = cell.topic.questions.filter(bloom_level=cell.bloom_level).count()
                
                if question_count < cell.question_count:
                    is_valid = False
                    validation_results.append({
                        'topic': cell.topic.name,
                        'bloom_level': cell.bloom_level.name,
                        'required': cell.question_count,
                        'available': question_count,
                        'status': 'insufficient'
                    })
                else:
                    validation_results.append({
                        'topic': cell.topic.name,
                        'bloom_level': cell.bloom_level.name,
                        'required': cell.question_count,
                        'available': question_count,
                        'status': 'sufficient'
                    })
            
            return JsonResponse({
                'valid': is_valid,
                'template_id': template_id,
                'validation_results': validation_results
            }, status=200)
            
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@login_required
def generate_tokens_page(request):
    """Render the token generation page"""
    exams = Exam.objects.filter(created_by=request.user)
    students = User.objects.filter(role='student')
    
    # Pre-select exam if specified in URL
    selected_exam_id = request.GET.get('exam_id')
    
    return render(request, 'exams/generate_tokens.html', {
        'exams': exams,
        'students': students,
        'selected_exam_id': selected_exam_id
    })

@login_required
def generate_exam_tokens(request):
    """Generate tokens for students to access an exam"""
    if request.method == 'POST':
        try:
            exam_id = request.POST.get('exam_id')
            student_ids = request.POST.getlist('student_ids')
            expires_in_hours = int(request.POST.get('expires_in_hours', 24))
            
            # Get the exam
            exam = get_object_or_404(Exam, id=exam_id, created_by=request.user)
            
            # Generate tokens for each student
            tokens = []
            import uuid
            from datetime import datetime, timedelta
            
            for student_id in student_ids:
                try:
                    student = User.objects.get(id=student_id, role='student')
                except User.DoesNotExist:
                    continue  # Skip if student not found
                
                # Generate unique token
                token_str = str(uuid.uuid4())
                
                # Calculate expiration time
                expires_at = timezone.now() + timedelta(hours=expires_in_hours)
                
                # Create token
                token = ExamToken.objects.create(
                    exam=exam,
                    student=student,
                    token=token_str,
                    expires_at=expires_at
                )
                
                tokens.append({
                    'token': token.token,
                    'student_name': student.get_full_name() or student.username,
                    'expires_at': token.expires_at
                })
            
            messages.success(request, f'Successfully generated {len(tokens)} tokens for {exam.title}')
            # Redirect to the token list page instead of rendering a separate template
            return redirect('exams:list_exam_tokens')
            
        except Exception as e:
            messages.error(request, f'Error generating tokens: {str(e)}')
            return redirect('exams:generate_tokens_page')
    
    # For GET requests, show the form
    exams = Exam.objects.filter(created_by=request.user)
    students = User.objects.filter(role='student')
    return render(request, 'exams/generate_tokens.html', {
        'exams': exams,
        'students': students
    })

@login_required
def enter_token(request):
    """Page for students to enter an exam token"""
    if request.method == 'POST':
        token = request.POST.get('token')
        if token:
            return redirect('exams:access_exam', token=token)
        else:
            messages.error(request, 'Please enter a valid token.')
    
    return render(request, 'exams/enter_token.html')

def access_exam(request, token):
    """Allow students to access an exam using a token"""
    try:
        # Get the exam token
        exam_token = get_object_or_404(ExamToken, token=token)
        
        # Check if token is expired
        if exam_token.expires_at < timezone.now():
            messages.error(request, 'This exam token has expired.')
            return render(request, 'exams/token_expired.html')
        
        # Check if token is already used
        if exam_token.is_used:
            messages.error(request, 'This exam token has already been used.')
            return render(request, 'exams/token_used.html')
        
        # Check if user is authorized to use this token
        if request.user != exam_token.student:
            messages.error(request, 'You are not authorized to use this exam token.')
            return render(request, 'exams/unauthorized.html')
        
        # If this is a GET request, show the exam confirmation page
        if request.method == 'GET':
            return render(request, 'exams/access_exam.html', {
                'exam': exam_token.exam,
                'token': exam_token
            })
        
        # If this is a POST request, start the exam
        elif request.method == 'POST':
            # Create exam attempt
            attempt = ExamAttempt.objects.create(
                exam=exam_token.exam,
                student=request.user
            )
            
            # Mark token as used
            exam_token.is_used = True
            exam_token.save()
            
            # Redirect to exam interface
            return redirect('exams:take_exam', attempt_id=attempt.id)
            
    except ExamToken.DoesNotExist:
        messages.error(request, 'Invalid exam token.')
        return render(request, 'exams/invalid_token.html')

@login_required
def take_exam(request, attempt_id):
    """Display the exam interface for a student to take the exam"""
    attempt = get_object_or_404(ExamAttempt, id=attempt_id, student=request.user)
    
    # Check if exam is already submitted
    if attempt.is_submitted:
        messages.error(request, 'This exam has already been submitted.')
        return render(request, 'exams/exam_submitted.html')
    
    # Get questions for this exam based on the template
    template = attempt.exam.template
    spec_cells = template.specification_cells.all()
    
    # Collect questions based on specification
    questions = []
    for cell in spec_cells:
        # Get required number of questions for this cell
        cell_questions = list(Question.objects.filter(
            topic=cell.topic,
            bloom_level=cell.bloom_level,
            created_by=template.created_by
        )[:cell.question_count])
        
        # Add to questions list
        questions.extend(cell_questions)
    
    # If no questions found
    if not questions:
        messages.error(request, 'No questions available for this exam.')
        return render(request, 'exams/no_questions.html')
    
    # Handle form submission
    if request.method == 'POST':
        # Process answers
        for question in questions:
            answer_key = f'question_{question.id}'
            if answer_key in request.POST:
                answer_text = request.POST[answer_key]
                
                # Create or update attempt item
                attempt_item, created = AttemptItem.objects.get_or_create(
                    attempt=attempt,
                    question=question,
                    defaults={'answer_text': answer_text}
                )
                if not created:
                    attempt_item.answer_text = answer_text
                    attempt_item.save()
        
        # Mark as submitted
        attempt.is_submitted = True
        attempt.completed_at = timezone.now()
        
        # Try to auto-grade if possible (for now, we'll just save without scoring)
        # In a real implementation, this would auto-grade MCQs
        attempt.save()
        
        messages.success(request, 'Exam submitted successfully!')
        return redirect('exams:exam_results', attempt_id=attempt.id)
    
    return render(request, 'exams/take_exam.html', {
        'attempt': attempt,
        'questions': questions,
        'duration': attempt.exam.duration_minutes
    })

@login_required
def exam_results(request, attempt_id):
    """Display exam results to the student"""
    attempt = get_object_or_404(ExamAttempt, id=attempt_id, student=request.user)
    
    # Check if exam is submitted
    if not attempt.is_submitted:
        messages.error(request, 'This exam has not been submitted yet.')
        return redirect('exams:take_exam', attempt_id=attempt_id)
    
    # Calculate score if not already set and attempt is graded
    if attempt.is_graded and attempt.score is None:
        attempt.score = attempt.calculate_score()
        attempt.save()
    
    # Get attempt items
    attempt_items = attempt.items.all()
    
    return render(request, 'exams/exam_results.html', {
        'attempt': attempt,
        'attempt_items': attempt_items
    })

@login_required
def student_dashboard(request):
    """Display the student dashboard"""
    # Get exams where the student has unused tokens
    available_exams_count = Exam.objects.filter(
        tokens__student=request.user,
        tokens__is_used=False,
        tokens__expires_at__gt=timezone.now()
    ).distinct().count()
    
    # Get exams where the student has attempts
    completed_exams_count = Exam.objects.filter(
        attempts__student=request.user
    ).distinct().count()
    
    # Calculate average score
    attempts = ExamAttempt.objects.filter(student=request.user, score__isnull=False)
    avg_score = 0
    if attempts.exists():
        avg_score = attempts.aggregate(Avg('score'))['score__avg']
    
    # Get recent attempts
    recent_attempts = ExamAttempt.objects.filter(
        student=request.user
    ).select_related('exam').order_by('-completed_at')[:5]
    
    return render(request, 'accounts/student_dashboard.html', {
        'available_exams_count': available_exams_count,
        'completed_exams_count': completed_exams_count,
        'avg_score': avg_score,
        'recent_attempts': recent_attempts
    })

@login_required
def student_exams(request):
    """Display list of exams available to the student"""
    # Get exams where the student has unused tokens
    available_exams = Exam.objects.filter(
        tokens__student=request.user,
        tokens__is_used=False,
        tokens__expires_at__gt=timezone.now()
    ).distinct()
    
    # Get exams where the student has attempts
    attempted_exams = Exam.objects.filter(
        attempts__student=request.user
    ).distinct()
    
    # Prepare attempted exams with their attempts
    attempted_exams_with_attempts = []
    for exam in attempted_exams:
        attempts = exam.attempts.filter(student=request.user)
        attempted_exams_with_attempts.append({
            'exam': exam,
            'attempts': attempts
        })
    
    return render(request, 'exams/student_exams.html', {
        'available_exams': available_exams,
        'attempted_exams_with_attempts': attempted_exams_with_attempts
    })

@login_required
def list_exam_tokens(request):
    """Display list of exam tokens generated by the instructor"""
    # Get tokens generated by the instructor for their exams
    tokens = ExamToken.objects.filter(
        exam__created_by=request.user
    ).select_related('exam', 'student').order_by('-created_at')
    
    from django.utils import timezone
    return render(request, 'exams/token_list.html', {
        'tokens': tokens,
        'now': timezone.now()
    })

@login_required
def exam_submissions_list(request):
    """Display list of all exam submissions for instructor's exams"""
    # Get all exam attempts for exams created by this instructor
    submissions = ExamAttempt.objects.filter(
        exam__created_by=request.user
    ).select_related('exam', 'student').order_by('-completed_at')
    
    return render(request, 'exams/submissions_list.html', {
        'submissions': submissions
    })

@login_required
def all_exam_submissions(request, exam_id):
    """Display all submissions for a specific exam"""
    # Get the exam and verify it belongs to this instructor
    exam = get_object_or_404(Exam, id=exam_id, created_by=request.user)
    
    # Get all attempts for this exam
    attempts = ExamAttempt.objects.filter(
        exam=exam
    ).select_related('student').order_by('-completed_at')
    
    return render(request, 'exams/all_exam_submissions.html', {
        'exam': exam,
        'attempts': attempts
    })

@login_required
def view_submission(request, attempt_id):
    """Display a specific exam submission with answers and scores"""
    # Get the attempt and verify the exam belongs to this instructor
    attempt = get_object_or_404(
        ExamAttempt, 
        id=attempt_id,
        exam__created_by=request.user
    )
    
    # Get all attempt items (questions and answers)
    attempt_items = attempt.items.select_related('question').all()
    
    if request.method == 'POST':
        # Handle grading submission
        total_points = 0
        earned_points = 0
        
        for item in attempt_items:
            points_awarded = request.POST.get(f'points_awarded_{item.id}')
            instructor_notes = request.POST.get(f'instructor_notes_{item.id}', '')
            
            if points_awarded is not None and points_awarded != '':
                try:
                    points_awarded = float(points_awarded)
                    # Ensure points don't exceed question value
                    max_points = float(item.question.points)
                    points_awarded = min(points_awarded, max_points)
                    
                    item.points_awarded = points_awarded
                    item.instructor_notes = instructor_notes
                    item.save()
                    
                    total_points += max_points
                    earned_points += points_awarded
                except ValueError:
                    # Invalid points value, skip
                    pass
            else:
                # Reset points if empty
                item.points_awarded = None
                item.instructor_notes = instructor_notes
                item.save()
        
        # Calculate and save overall score
        if total_points > 0:
            attempt.score = round((earned_points / total_points) * 100, 2)
        else:
            attempt.score = 0
            
        attempt.is_graded = True
        attempt.save()
        
        messages.success(request, 'Exam graded successfully!')
        return redirect('exams:view_submission', attempt_id=attempt_id)
    
    return render(request, 'exams/view_submission.html', {
        'attempt': attempt,
        'attempt_items': attempt_items
    })
