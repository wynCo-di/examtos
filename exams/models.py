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
        """Calculate the score for this attempt based on graded items and apply violation deductions"""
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
        
        # Calculate base percentage
        if total_points > 0:
            base_score = (earned_points / total_points) * 100
        else:
            base_score = 0
        
        # Apply violation deductions
        total_deduction = 0
        violations = self.violations.all()
        for violation in violations:
            if violation.grade_deduction:
                total_deduction += violation.grade_deduction
        
        # Apply deductions (minimum score is 0)
        final_score = max(0, base_score - total_deduction)
        
        return round(final_score, 2)
    
    def get_total_violation_deduction(self):
        """Calculate total percentage deduction from violations"""
        return sum(violation.grade_deduction for violation in self.violations.all() if violation.grade_deduction)
    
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

class ProctoringViolation(models.Model):
    """Model to track proctoring violations during exams"""
    VIOLATION_TYPES = [
        ('multiple_faces', 'Multiple Faces Detected'),
        ('no_face', 'No Face Detected'),
        ('no_face_timeout', 'Extended No Face Detection'),
        ('camera_disabled', 'Camera Disabled'),
        ('tab_switch', 'Tab Switching Detected'),
        ('window_blur', 'Window Focus Lost'),
        ('other', 'Other Violation')
    ]
    
    attempt = models.ForeignKey(ExamAttempt, on_delete=models.CASCADE, related_name='violations')
    violation_type = models.CharField(max_length=20, choices=VIOLATION_TYPES)
    reason = models.TextField()
    violation_data = models.TextField(default='{}', blank=True, help_text='JSON data stored as text')  # Store detailed violation information as JSON string
    timestamp = models.DateTimeField(auto_now_add=True)
    is_exam_terminated = models.BooleanField(default=False)
    grade_deduction = models.DecimalField(max_digits=5, decimal_places=2, default=0, help_text="Percentage deduction from final grade")
    
    def __str__(self):
        return f"Violation: {self.get_violation_type_display()} - {self.attempt.exam.title} ({self.attempt.student.username})"
    
    def get_violation_data_dict(self):
        """Parse violation_data JSON string and return as dictionary"""
        if not self.violation_data:
            return {}
        try:
            import json
            return json.loads(self.violation_data)
        except json.JSONDecodeError:
            return {}
    
    def set_violation_data_dict(self, data_dict):
        """Set violation_data from dictionary"""
        import json
        self.violation_data = json.dumps(data_dict)
    
    class Meta:
        ordering = ['-timestamp']

# Create your models here.