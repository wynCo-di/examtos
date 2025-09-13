#!/usr/bin/env python
"""
Debug the exam token display issue
"""
import os
import sys
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'examtos.settings')
django.setup()

from django.contrib.auth import get_user_model
from exams.models import Exam, ExamToken
from django.utils import timezone

User = get_user_model()

def debug_token_issue():
    print("Debugging Exam Token Display Issue...")
    
    # Check all users
    print("\n=== Users in System ===")
    users = User.objects.all()
    for user in users:
        print(f"  {user.username} ({user.role}) - ID: {user.id}")
    
    # Check all exams
    print("\n=== Exams in System ===")
    exams = Exam.objects.all()
    for exam in exams:
        print(f"  {exam.title} - Created by: {exam.created_by.username} (ID: {exam.created_by.id})")
    
    # Check all tokens
    print("\n=== All Exam Tokens ===")
    tokens = ExamToken.objects.all().select_related('exam', 'student')
    print(f"Total tokens: {tokens.count()}")
    
    for token in tokens:
        status = "EXPIRED" if token.expires_at < timezone.now() else "ACTIVE"
        used_status = "USED" if token.is_used else "UNUSED"
        print(f"  Token: {token.token[:8]}...")
        print(f"    Exam: {token.exam.title}")
        print(f"    Student: {token.student.username}")
        print(f"    Created by: {token.exam.created_by.username}")
        print(f"    Created at: {token.created_at}")
        print(f"    Expires at: {token.expires_at}")
        print(f"    Status: {status}, {used_status}")
        print()
    
    # Check tokens for each instructor
    print("\n=== Tokens by Instructor ===")
    instructors = User.objects.filter(role='instructor')
    for instructor in instructors:
        instructor_tokens = ExamToken.objects.filter(
            exam__created_by=instructor
        ).select_related('exam', 'student')
        
        print(f"Instructor: {instructor.username} (ID: {instructor.id})")
        print(f"  Tokens count: {instructor_tokens.count()}")
        
        for token in instructor_tokens:
            print(f"    {token.exam.title} -> {token.student.username} ({token.token[:8]}...)")
    
    # Test the view query specifically
    print("\n=== Testing View Query ===")
    # Simulate what the view does
    test_user = User.objects.filter(role='instructor').first()
    if test_user:
        print(f"Testing with user: {test_user.username}")
        
        # This is the exact query from the view
        tokens = ExamToken.objects.filter(
            exam__created_by=test_user
        ).select_related('exam', 'student').order_by('-created_at')
        
        print(f"Query result count: {tokens.count()}")
        for token in tokens:
            print(f"  {token.exam.title} -> {token.student.username}")
    
    # Check recent token generation
    print("\n=== Recent Token Activity ===")
    recent_tokens = ExamToken.objects.filter(
        created_at__gte=timezone.now() - timezone.timedelta(hours=24)
    ).select_related('exam', 'student')
    
    print(f"Tokens created in last 24 hours: {recent_tokens.count()}")
    for token in recent_tokens:
        print(f"  {token.created_at}: {token.exam.title} -> {token.student.username}")

if __name__ == "__main__":
    debug_token_issue()
