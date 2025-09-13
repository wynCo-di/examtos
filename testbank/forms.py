from django import forms
from django.forms import formset_factory
from .models import Question, Topic, BloomLevel, QuestionChoice

class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = ['text', 'question_type', 'topic', 'bloom_level', 'difficulty', 'points', 'tags']
        widgets = {
            'text': forms.Textarea(attrs={'rows': 4, 'class': 'w-full p-3 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500', 'placeholder': 'Enter your question text here...'}),
            'question_type': forms.Select(attrs={'class': 'w-full p-3 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500', 'id': 'question-type-select'}),
            'topic': forms.Select(attrs={'class': 'w-full p-3 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500'}),
            'bloom_level': forms.Select(attrs={'class': 'w-full p-3 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500'}),
            'difficulty': forms.Select(attrs={'class': 'w-full p-3 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500'}),
            'points': forms.NumberInput(attrs={'class': 'w-full p-3 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500', 'step': '0.25', 'min': '0.25'}),
            'tags': forms.TextInput(attrs={'class': 'w-full p-3 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500', 'placeholder': 'e.g., algebra, equations, quadratic (comma-separated)'}),
        }

class QuestionChoiceForm(forms.ModelForm):
    class Meta:
        model = QuestionChoice
        fields = ['choice_letter', 'choice_text', 'is_correct']
        widgets = {
            'choice_letter': forms.TextInput(attrs={
                'class': 'w-16 p-2 border border-gray-300 rounded-md text-center font-bold focus:outline-none focus:ring-2 focus:ring-blue-500',
                'maxlength': '1',
                'placeholder': 'A'
            }),
            'choice_text': forms.Textarea(attrs={
                'rows': 2,
                'class': 'flex-1 p-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Enter choice text...'
            }),
            'is_correct': forms.CheckboxInput(attrs={
                'class': 'w-5 h-5 text-blue-600 border-gray-300 rounded focus:ring-blue-500'
            })
        }

# Create a formset for multiple choice options
QuestionChoiceFormSet = formset_factory(
    QuestionChoiceForm,
    extra=4,  # Show 4 choice fields by default (A, B, C, D)
    max_num=6,  # Maximum 6 choices (A, B, C, D, E, F)
    can_delete=True
)

class TopicForm(forms.ModelForm):
    class Meta:
        model = Topic
        fields = ['name', 'description', 'parent']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded', 'placeholder': 'Enter topic name'}),
            'description': forms.Textarea(attrs={'rows': 3, 'class': 'w-full p-2 border border-gray-300 rounded', 'placeholder': 'Enter topic description (optional)'}),
            'parent': forms.Select(attrs={'class': 'w-full p-2 border border-gray-300 rounded'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['parent'].queryset = Topic.objects.all()
        self.fields['parent'].empty_label = "No parent (Main topic)"
        self.fields['description'].required = False

class BloomLevelForm(forms.ModelForm):
    class Meta:
        model = BloomLevel
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded', 'placeholder': 'Enter bloom level name'}),
            'description': forms.Textarea(attrs={'rows': 3, 'class': 'w-full p-2 border border-gray-300 rounded', 'placeholder': 'Enter bloom level description (optional)'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['description'].required = False