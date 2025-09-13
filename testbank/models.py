from django.db import models
from accounts.models import User

class BloomLevel(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['id']

class Topic(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='subtopics')
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']

class Question(models.Model):
    QUESTION_TYPES = [
        ('mcq', 'Multiple Choice'),
        ('tf', 'True/False'),
        ('sa', 'Short Answer'),
        ('la', 'Long Answer'),
    ]
    
    text = models.TextField()
    question_type = models.CharField(max_length=10, choices=QUESTION_TYPES)
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='questions')
    bloom_level = models.ForeignKey(BloomLevel, on_delete=models.CASCADE, related_name='questions')
    difficulty = models.IntegerField(choices=[(i, i) for i in range(1, 6)])  # 1-5 scale
    points = models.DecimalField(max_digits=5, decimal_places=2, default=1.00)
    tags = models.CharField(max_length=200, blank=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='questions')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.text[:50]}..." if len(self.text) > 50 else self.text

    class Meta:
        ordering = ['-created_at']

class QuestionChoice(models.Model):
    """Model for multiple choice question options"""
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='choices')
    choice_letter = models.CharField(max_length=1, help_text="A, B, C, D, etc.")
    choice_text = models.TextField(help_text="The text for this choice option")
    is_correct = models.BooleanField(default=False, help_text="Mark this as the correct answer")
    order = models.IntegerField(default=0, help_text="Order of this choice in the list")

    def __str__(self):
        return f"{self.choice_letter}. {self.choice_text[:30]}..."

    class Meta:
        ordering = ['order', 'choice_letter']
        unique_together = ('question', 'choice_letter')

# Create your models here.
