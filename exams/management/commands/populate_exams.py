from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils import timezone
from exams.models import Exam, ExamToken
from testspecs.models import TestTemplate
import uuid
from datetime import timedelta

class Command(BaseCommand):
    help = 'Populate the database with sample exams and tokens for testing'

    def handle(self, *args, **options):
        User = get_user_model()
        
        # Get or create test users
        instructor, created = User.objects.get_or_create(
            username='instructor1',
            defaults={
                'email': 'instructor1@example.com',
                'role': 'instructor',
                'first_name': 'John',
                'last_name': 'Instructor'
            }
        )
        if created:
            instructor.set_password('password123')
            instructor.save()
            self.stdout.write(f'Created instructor user: {instructor.username}')
        
        student1, created = User.objects.get_or_create(
            username='student1',
            defaults={
                'email': 'student1@example.com',
                'role': 'student',
                'first_name': 'Alice',
                'last_name': 'Student'
            }
        )
        if created:
            student1.set_password('password123')
            student1.save()
            self.stdout.write(f'Created student user: {student1.username}')
        
        student2, created = User.objects.get_or_create(
            username='student2',
            defaults={
                'email': 'student2@example.com',
                'role': 'student',
                'first_name': 'Bob',
                'last_name': 'Student'
            }
        )
        if created:
            student2.set_password('password123')
            student2.save()
            self.stdout.write(f'Created student user: {student2.username}')
        
        # Get or create a test template
        template, created = TestTemplate.objects.get_or_create(
            name='Sample Midterm Template',
            defaults={
                'description': 'A sample template for testing purposes',
                'created_by': instructor
            }
        )
        if created:
            self.stdout.write(f'Created test template: {template.name}')
        
        # Create sample exams
        exam1, created = Exam.objects.get_or_create(
            title='Sample Midterm Exam',
            defaults={
                'description': 'A sample midterm exam for testing',
                'template': template,
                'created_by': instructor,
                'duration_minutes': 60
            }
        )
        if created:
            self.stdout.write(f'Created exam: {exam1.title}')
        
        exam2, created = Exam.objects.get_or_create(
            title='Sample Final Exam',
            defaults={
                'description': 'A sample final exam for testing',
                'template': template,
                'created_by': instructor,
                'duration_minutes': 120
            }
        )
        if created:
            self.stdout.write(f'Created exam: {exam2.title}')
        
        # Create exam tokens for students
        token1, created = ExamToken.objects.get_or_create(
            exam=exam1,
            student=student1,
            defaults={
                'token': str(uuid.uuid4()),
                'expires_at': timezone.now() + timedelta(hours=24)
            }
        )
        if created:
            self.stdout.write(f'Created token for {student1.username} for {exam1.title}')
        
        token2, created = ExamToken.objects.get_or_create(
            exam=exam1,
            student=student2,
            defaults={
                'token': str(uuid.uuid4()),
                'expires_at': timezone.now() + timedelta(hours=24)
            }
        )
        if created:
            self.stdout.write(f'Created token for {student2.username} for {exam1.title}')
        
        token3, created = ExamToken.objects.get_or_create(
            exam=exam2,
            student=student1,
            defaults={
                'token': str(uuid.uuid4()),
                'expires_at': timezone.now() + timedelta(hours=48)
            }
        )
        if created:
            self.stdout.write(f'Created token for {student1.username} for {exam2.title}')
        
        self.stdout.write(
            self.style.SUCCESS(
                'Successfully populated database with sample exams and tokens.\n'
                'Instructor login: instructor1 / password123\n'
                'Student logins: student1 / password123, student2 / password123'
            )
        )