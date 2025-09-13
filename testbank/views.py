from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.core.paginator import Paginator
from .models import Question, Topic, BloomLevel, QuestionChoice
from .forms import QuestionForm, TopicForm, BloomLevelForm

@login_required
def question_list(request):
    """Enhanced question list with filtering and search capabilities"""
    questions = Question.objects.filter(created_by=request.user).select_related('topic', 'bloom_level').order_by('-created_at')

    # Get filter parameters
    search_query = request.GET.get('search', '')
    question_type = request.GET.get('type', '')
    topic_id = request.GET.get('topic', '')
    bloom_id = request.GET.get('bloom', '')
    difficulty = request.GET.get('difficulty', '')

    # Apply filters
    if search_query:
        from django.db.models import Q
        questions = questions.filter(
            Q(text__icontains=search_query) |
            Q(tags__icontains=search_query)
        )

    if question_type:
        questions = questions.filter(question_type=question_type)

    if topic_id:
        questions = questions.filter(topic_id=topic_id)

    if bloom_id:
        questions = questions.filter(bloom_level_id=bloom_id)

    if difficulty:
        questions = questions.filter(difficulty=difficulty)

    # Pagination
    paginator = Paginator(questions, 12)  # Show 12 questions per page for better card layout
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Get all topics and bloom levels for filter dropdowns
    topics = Topic.objects.all().order_by('name')
    bloom_levels = BloomLevel.objects.all().order_by('id')

    # Get total question count for the user
    total_questions = Question.objects.filter(created_by=request.user).count()

    context = {
        'page_obj': page_obj,
        'topics': topics,
        'bloom_levels': bloom_levels,
        'total_questions': total_questions,
        'current_filters': {
            'search': search_query,
            'type': question_type,
            'topic': topic_id,
            'bloom': bloom_id,
            'difficulty': difficulty,
        }
    }

    return render(request, 'testbank/question_list.html', context)

@login_required
def create_question(request):
    if request.method == 'POST':
        form = QuestionForm(request.POST)
        if form.is_valid():
            question = form.save(commit=False)
            question.created_by = request.user
            question.save()

            # Handle multiple choice options if question type is MCQ
            if question.question_type == 'mcq':
                # Get choice data from POST
                choice_count = 0
                correct_answer_index = request.POST.get('correct_answer')

                # Process each choice
                for key in request.POST.keys():
                    if key.startswith('choice_text_'):
                        index = key.split('_')[-1]
                        choice_text = request.POST.get(key, '').strip()
                        choice_letter = request.POST.get(f'choice_letter_{index}', '')

                        if choice_text and choice_letter:  # Only save non-empty choices
                            is_correct = (correct_answer_index == index)
                            QuestionChoice.objects.create(
                                question=question,
                                choice_letter=choice_letter,
                                choice_text=choice_text,
                                is_correct=is_correct,
                                order=int(index)
                            )
                            choice_count += 1

                # Validate that MCQ has at least 2 choices and one correct answer
                if choice_count < 2:
                    question.delete()  # Remove the question if invalid
                    messages.error(request, 'Multiple choice questions must have at least 2 choices.')
                    form = QuestionForm(request.POST)
                    return render(request, 'testbank/create_question.html', {
                        'form': form,
                        'topics': Topic.objects.all(),
                        'bloom_levels': BloomLevel.objects.all()
                    })

                if not correct_answer_index:
                    question.delete()  # Remove the question if invalid
                    messages.error(request, 'Please select the correct answer for the multiple choice question.')
                    form = QuestionForm(request.POST)
                    return render(request, 'testbank/create_question.html', {
                        'form': form,
                        'topics': Topic.objects.all(),
                        'bloom_levels': BloomLevel.objects.all()
                    })

            messages.success(request, 'Question created successfully!')
            return redirect('testbank:question_list')
        else:
            messages.error(request, 'Please correct the errors below.')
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
    choices = None
    if question.question_type == 'mcq':
        choices = question.choices.all().order_by('order', 'choice_letter')

    return render(request, 'testbank/question_detail.html', {
        'question': question,
        'choices': choices
    })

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
    topics = Topic.objects.all().order_by('name')
    paginator = Paginator(topics, 10)  # Show 10 topics per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'testbank/topic_list.html', {'page_obj': page_obj})

@login_required
def create_topic(request):
    if request.method == 'POST':
        form = TopicForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Topic created successfully!')
            return redirect('testbank:topic_list')
    else:
        form = TopicForm()

    return render(request, 'testbank/create_topic.html', {'form': form})

@login_required
def edit_topic(request, topic_id):
    topic = get_object_or_404(Topic, id=topic_id)

    if request.method == 'POST':
        form = TopicForm(request.POST, instance=topic)
        if form.is_valid():
            form.save()
            messages.success(request, 'Topic updated successfully!')
            return redirect('testbank:topic_list')
    else:
        form = TopicForm(instance=topic)

    return render(request, 'testbank/edit_topic.html', {'form': form, 'topic': topic})

@login_required
def delete_topic(request, topic_id):
    topic = get_object_or_404(Topic, id=topic_id)

    if request.method == 'POST':
        # Check if topic has questions
        if topic.questions.exists():
            messages.error(request, f'Cannot delete topic "{topic.name}" because it has associated questions.')
        else:
            topic_name = topic.name
            topic.delete()
            messages.success(request, f'Topic "{topic_name}" deleted successfully!')
        return redirect('testbank:topic_list')

    return render(request, 'testbank/delete_topic.html', {'topic': topic})

@login_required
def bloom_level_list(request):
    bloom_levels = BloomLevel.objects.all().order_by('id')
    paginator = Paginator(bloom_levels, 10)  # Show 10 bloom levels per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'testbank/bloom_level_list.html', {'page_obj': page_obj})

@login_required
def create_bloom_level(request):
    if request.method == 'POST':
        form = BloomLevelForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Bloom level created successfully!')
            return redirect('testbank:bloom_level_list')
    else:
        form = BloomLevelForm()

    return render(request, 'testbank/create_bloom_level.html', {'form': form})

@login_required
def edit_bloom_level(request, bloom_level_id):
    bloom_level = get_object_or_404(BloomLevel, id=bloom_level_id)

    if request.method == 'POST':
        form = BloomLevelForm(request.POST, instance=bloom_level)
        if form.is_valid():
            form.save()
            messages.success(request, 'Bloom level updated successfully!')
            return redirect('testbank:bloom_level_list')
    else:
        form = BloomLevelForm(instance=bloom_level)

    return render(request, 'testbank/edit_bloom_level.html', {'form': form, 'bloom_level': bloom_level})

@login_required
def delete_bloom_level(request, bloom_level_id):
    bloom_level = get_object_or_404(BloomLevel, id=bloom_level_id)

    if request.method == 'POST':
        # Check if bloom level has questions
        if bloom_level.questions.exists():
            messages.error(request, f'Cannot delete bloom level "{bloom_level.name}" because it has associated questions.')
        else:
            bloom_level_name = bloom_level.name
            bloom_level.delete()
            messages.success(request, f'Bloom level "{bloom_level_name}" deleted successfully!')
        return redirect('testbank:bloom_level_list')

    return render(request, 'testbank/delete_bloom_level.html', {'bloom_level': bloom_level})