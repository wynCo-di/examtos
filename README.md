# EXAMTOS - Examination Token-based Online System

EXAMTOS is a Django-based web application for creating and managing online examinations with token-based access control.

## Features

### Instructor Features
- **Question Bank Management**: Create, edit, and organize questions by topics and Bloom's taxonomy levels
- **Test Template Creation**: Design exam templates specifying the number and type of questions for each topic/Bloom level combination
- **Exam Generation**: Generate exams from templates with automatic question selection
- **Token-based Access Control**: Generate unique tokens for students to access exams
- **Exam Submission Review**: View and evaluate student exam submissions with detailed answers and scoring
- **Manual Grading**: Grade student submissions with point allocation and feedback
- **Analytics Dashboard**: Monitor exam statistics and student performance

### Student Features
- **Token-based Exam Access**: Access exams using unique tokens provided by instructors
- **Exam Taking Interface**: User-friendly interface for taking exams with timer
- **Results Viewing**: View exam results and scores after grading
- **Status Tracking**: See grading status (Under Review / Graded) for submitted exams

## Getting Started

### Prerequisites
- Python 3.8+
- Django 4.2+
- PostgreSQL or SQLite (for development)

### Installation
1. Clone the repository
2. Create a virtual environment: `python -m venv venv`
3. Activate the virtual environment: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Run migrations: `python manage.py migrate`
6. Create a superuser: `python manage.py createsuperuser`
7. Start the development server: `python manage.py runserver`

### Sample Data Population
To populate the database with sample data for testing:
```bash
python manage.py populate_exams
```

This creates:
- Instructor user: `instructor1` / `password123`
- Student users: `student1` / `password123`, `student2` / `password123`
- Sample exams and tokens for testing

For Criminology-specific data:
```bash
python manage.py populate_criminology
python manage.py populate_criminology_templates
python manage.py generate_criminology_exams
python manage.py generate_criminology_tokens
```

To grade sample exams for testing:
```bash
python manage.py grade_sample_exam --auto-grade
```

## Usage

### Instructor Workflow
1. **Create Questions**: Add questions to the question bank, categorizing them by topic and Bloom's level
2. **Design Templates**: Create test templates specifying question distribution
3. **Generate Exams**: Create exams from templates
4. **Distribute Tokens**: Generate and distribute unique tokens to students
5. **Review Submissions**: View and evaluate student exam submissions
6. **Grade Exams**: Manually grade exams by assigning points to each question
7. **Provide Feedback**: Add instructor notes for each question

### Student Workflow
1. **Access Exam**: Enter the provided token to access an exam
2. **Take Exam**: Complete the exam within the time limit
3. **Submit Exam**: Submit the exam for grading
4. **View Status**: Check grading status (Under Review / Graded)
5. **View Results**: See results, scores, and instructor feedback after grading

## Exam Submission Review and Grading

Instructors can review and grade student exam submissions through the "Exam Submissions" section in the instructor dashboard. This feature provides:

- **List of All Submissions**: View all exam submissions from students with key details
- **Exam-specific Submissions**: See all submissions for a specific exam
- **Detailed Submission View**: Review individual student answers with:
  - Question text
  - Student's answer
  - Point allocation interface
  - Instructor notes section
  - Automatic score calculation
- **Grading Workflow**:
  1. View submission details
  2. Assign points to each question (up to the question's maximum points)
  3. Add instructor notes for feedback
  4. Save grades to automatically calculate overall score
- **Navigation**: Easy navigation between different views and exams

To access the submission review:
1. Log in as an instructor
2. Navigate to "Exam Submissions" in the sidebar
3. Browse submissions by student or exam
4. Click "View Details" to see a specific submission
5. Assign points and add notes for each question
6. Click "Save Grades" to finalize grading

## Project Structure
- `accounts/`: User authentication and authorization
- `exams/`: Exam management, token handling, and attempt tracking
- `testbank/`: Question bank management
- `testspecs/`: Test template and specification management
- `templates/`: HTML templates for the user interface

## Contributing
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a pull request

## License
This project is licensed under the MIT License - see the LICENSE file for details.