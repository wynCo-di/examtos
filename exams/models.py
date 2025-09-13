from django.db import models
from accounts.models import User
from testbank.models import Question
from testspecs.models import TestTemplate

class Exam(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    template = models.ForeignKey(TestTemplate, on_delete=models.CASCADE, related_name='exams')
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='exams')
    created_at = models.DateTimeField(auto_now_add=True)
    scheduled_at = models.DateTimeField(null=True, blank=True)
    duration_minutes = models.IntegerField(default=60)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-created_at']

class ExamQuestion(models.Model):
    """Model to represent questions assigned to a specific exam"""
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='exam_questions')
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    order = models.IntegerField(default=0)  # Order of question in exam
    
    def __str__(self):
        return f"{self.exam.title} - Question {self.order}"
    
    class Meta:
        ordering = ['order']
        unique_together = ('exam', 'question')

class ExamToken(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='tokens')
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='exam_tokens')
    token = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    is_used = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Token for {self.exam.title} - {self.student.username}"
    
    class Meta:
        unique_together = ('exam', 'student')

class ExamAttempt(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='attempts')
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='exam_attempts')
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    score = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    is_submitted = models.BooleanField(default=False)
    is_graded = models.BooleanField(default=False)  # New field to track if instructor has graded
    
    def __str__(self):
        return f"{self.exam.title} - {self.student.username}"
    
    def calculate_score(self):
        """Calculate the score for this attempt based on graded items"""
        if not self.is_submitted:
            return None
            
        total_points = 0
        earned_points = 0
        
        # Get all attempt items
        items = self.items.all()
        
        for item in items:
            # Add question's total points
            total_points += float(item.question.points)
            
            # Add earned points if graded
            if item.points_awarded is not None:
                earned_points += float(item.points_awarded)
        
        # Calculate percentage
        if total_points > 0:
            return round((earned_points / total_points) * 100, 2)
        return 0
    
    def auto_grade_mcq(self):
        """Automatically grade multiple choice questions (placeholder for future implementation)"""
        # This would require correct answers to be stored in the Question model
        pass
    
    class Meta:
        unique_together = ('exam', 'student')

class AttemptItem(models.Model):
    attempt = models.ForeignKey(ExamAttempt, on_delete=models.CASCADE, related_name='items')
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    answer_text = models.TextField(blank=True)
    answer_choice = models.CharField(max_length=10, blank=True)  # For MCQ answers
    is_correct = models.BooleanField(null=True, blank=True)
    points_awarded = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    instructor_notes = models.TextField(blank=True)  # New field for instructor feedback
    
    def __str__(self):
        return f"Attempt item for {self.attempt}"
    
    class Meta:
        unique_together = ('attempt', 'question')

# Create your models here.