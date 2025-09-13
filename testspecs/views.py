from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.core.paginator import Paginator
from .models import TestTemplate, SpecificationCell
from testbank.models import Topic, BloomLevel
from .forms import TestTemplateForm, SpecificationCellForm

@login_required
def template_list(request):
    templates = TestTemplate.objects.filter(created_by=request.user).order_by('-created_at')
    paginator = Paginator(templates, 6)  # Show 6 templates per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'testspecs/template_list.html', {'page_obj': page_obj})

@login_required
def create_template(request):
    if request.method == 'POST':
        form = TestTemplateForm(request.POST)
        if form.is_valid():
            template = form.save(commit=False)
            template.created_by = request.user
            template.save()
            messages.success(request, 'Template created successfully!')
            return redirect('testspecs:template_list')
    else:
        form = TestTemplateForm()
    
    topics = Topic.objects.all()
    bloom_levels = BloomLevel.objects.all()
    return render(request, 'testspecs/create_template.html', {
        'form': form,
        'topics': topics,
        'bloom_levels': bloom_levels
    })

@login_required
def template_detail(request, template_id):
    template = get_object_or_404(TestTemplate, id=template_id, created_by=request.user)
    return render(request, 'testspecs/template_detail.html', {'template': template})

@login_required
def edit_template(request, template_id):
    template = get_object_or_404(TestTemplate, id=template_id, created_by=request.user)
    
    if request.method == 'POST':
        form = TestTemplateForm(request.POST, instance=template)
        if form.is_valid():
            form.save()
            messages.success(request, 'Template updated successfully!')
            return redirect('testspecs:template_detail', template_id=template.id)
    else:
        form = TestTemplateForm(instance=template)
    
    topics = Topic.objects.all()
    bloom_levels = BloomLevel.objects.all()
    return render(request, 'testspecs/edit_template.html', {
        'form': form,
        'template': template,
        'topics': topics,
        'bloom_levels': bloom_levels
    })

@login_required
def validate_template(request, template_id):
    template = get_object_or_404(TestTemplate, id=template_id, created_by=request.user)
    
    # Validation logic
    spec_cells = template.specification_cells.all()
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
    
    return render(request, 'testspecs/validate_template.html', {
        'template': template,
        'validation_results': validation_results,
        'is_valid': is_valid
    })