from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .models import Question, Topic, BloomLevel
from .forms import QuestionForm

@login_required
def question_list(request):
    questions = Question.objects.filter(created_by=request.user)
    return render(request, 'testbank/question_list.html', {'questions': questions})

@login_required
def create_question(request):
    if request.method == 'POST':
        form = QuestionForm(request.POST)
        if form.is_valid():
            question = form.save(commit=False)
            question.created_by = request.user
            question.save()
            messages.success(request, 'Question created successfully!')
            return redirect('testbank:question_list')
    else:
        form = QuestionForm()
    
    topics = Topic.objects.all()
    bloom_levels = BloomLevel.objects.all()
    return render(request, 'testbank/create_question.html', {
        'form': form,
        'topics': topics,
        'bloom_levels': bloom_levels
    })

@login_required
def question_detail(request, question_id):
    question = get_object_or_404(Question, id=question_id, created_by=request.user)
    return render(request, 'testbank/question_detail.html', {'question': question})

@login_required
def edit_question(request, question_id):
    question = get_object_or_404(Question, id=question_id, created_by=request.user)
    
    if request.method == 'POST':
        form = QuestionForm(request.POST, instance=question)
        if form.is_valid():
            form.save()
            messages.success(request, 'Question updated successfully!')
            return redirect('testbank:question_detail', question_id=question.id)
    else:
        form = QuestionForm(instance=question)
    
    topics = Topic.objects.all()
    bloom_levels = BloomLevel.objects.all()
    return render(request, 'testbank/edit_question.html', {
        'form': form,
        'question': question,
        'topics': topics,
        'bloom_levels': bloom_levels
    })

@login_required
def topic_list(request):
    topics = Topic.objects.all()
    return render(request, 'testbank/topic_list.html', {'topics': topics})

@login_required
def bloom_level_list(request):
    bloom_levels = BloomLevel.objects.all()
    return render(request, 'testbank/bloom_level_list.html', {'bloom_levels': bloom_levels})