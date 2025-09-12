from django import forms
from .models import Question, Topic, BloomLevel

class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = ['text', 'question_type', 'topic', 'bloom_level', 'difficulty', 'points', 'tags']
        widgets = {
            'text': forms.Textarea(attrs={'rows': 4, 'class': 'w-full p-2 border border-gray-300 rounded'}),
            'question_type': forms.Select(attrs={'class': 'w-full p-2 border border-gray-300 rounded'}),
            'topic': forms.Select(attrs={'class': 'w-full p-2 border border-gray-300 rounded'}),
            'bloom_level': forms.Select(attrs={'class': 'w-full p-2 border border-gray-300 rounded'}),
            'difficulty': forms.Select(attrs={'class': 'w-full p-2 border border-gray-300 rounded'}),
            'points': forms.NumberInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded', 'step': '0.25'}),
            'tags': forms.TextInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded', 'placeholder': 'e.g., algebra, equations, quadratic'}),
        }