# EXAMTOS - Online Exam Management System

A comprehensive Django-based online examination platform for educational institutions, featuring advanced test generation, secure exam delivery, and detailed analytics.

## 🚀 Project Overview

EXAMTOS is a full-featured exam management system that provides:
- **Test Bank Management**: Organize questions by topics and Bloom's taxonomy
- **Template-Based Exam Generation**: Create exams using specification templates
- **Secure Exam Delivery**: Token-based access with proctoring capabilities
- **Real-time Analytics**: Comprehensive reporting and statistics
- **Multi-role Support**: Instructors, students, and administrators

## 📋 Completed Features

### ✅ Core System Architecture
- **Django 5.0** with modern Python practices
- **SQLite** database with UUID primary keys
- **Tailwind CSS** for responsive UI design
- **Alpine.js** for interactive components
- **uv** for Python environment management

### ✅ User Management (`accounts` app)
- Custom User model with role-based permissions
- Authentication system with login/logout
- Dashboard interfaces for different user types
- Middleware for access control and security

### ✅ Test Bank Management (`testbank` app)
- **Question Management**: Create, edit, and organize questions
- **Topic Hierarchy**: Nested topic structure with full paths
- **Bloom's Taxonomy**: Cognitive level classification
- **Question Types**: Multiple choice, true/false, short answer, essay
- **Advanced Features**: Tagging, difficulty levels, review system
- **Bulk Operations**: Import/export capabilities

### ✅ Test Specifications (`testspecs` app)
- **Template System**: Define exam structure and requirements
- **Specification Matrix**: Map topics to Bloom levels with question counts
- **Validation Engine**: Ensure sufficient questions for generation
- **Template Management**: Create, edit, and share templates

### ✅ Exam Generation & Delivery (`exams` app)
- **Intelligent Generation**: Create exams from templates with validation
- **Secure Access**: Token-based exam access with IP restrictions
- **Real-time Interface**: AJAX-powered question navigation
- **Progress Tracking**: Visual progress indicators and timers
- **Auto-save**: Automatic answer saving every 30 seconds
- **Multiple Question Types**: Full support for all question formats
- **Results System**: Detailed feedback and scoring

### ✅ API Endpoints
- **RESTful APIs**: JSON endpoints for exam generation and management
- **Token Management**: Bulk token generation for students
- **Validation APIs**: Template feasibility checking
- **Public Endpoints**: Token validation and exam access

## 🛠 Technology Stack

### Backend
- **Django 5.0**: Web framework
- **Python 3.11+**: Programming language
- **SQLite**: Database (easily upgradeable to PostgreSQL)
- **uv**: Package and environment management

### Frontend
- **Tailwind CSS**: Utility-first CSS framework
- **Alpine.js**: Lightweight JavaScript framework
- **HTML5**: Modern semantic markup
- **Responsive Design**: Mobile-first approach

### Development Tools
- **Django Management Commands**: Custom commands for testing and setup
- **Comprehensive Testing**: Unit tests and integration tests
- **Development Server**: Built-in Django development server

## 📁 Project Structure

```
EXAMTOS/
├── EXAMTOS/                # Main project settings
│   ├── settings.py         # Django configuration
│   ├── urls.py             # Main URL routing
│   └── wsgi.py             # WSGI configuration
├── accounts/               # User management
│   ├── models.py           # Custom User model
│   ├── views.py            # Authentication views
│   ├── middleware.py       # Security middleware
│   └── decorators.py       # Permission decorators
├── testbank/               # Question management
│   ├── models.py           # Question, Topic, BloomLevel models
│   ├── views.py            # CRUD operations
│   ├── services.py         # Business logic
│   └── management/         # Custom commands
├── testspecs/              # Test templates
│   ├── models.py           # TestTemplate, SpecificationCell models
│   ├── views.py            # Template management
│   └── services.py         # Template validation
├── exams/                  # Exam delivery
│   ├── models.py           # Exam, ExamAttempt, AttemptItem models
│   ├── views.py            # Exam taking interface
│   ├── services.py         # Exam generation and management
│   ├── api_urls.py         # API routing
│   └── simple_api.py       # JSON API endpoints
├── templates/              # HTML templates
│   ├── base.html           # Base template
│   ├── accounts/           # User interface templates
│   ├── testbank/           # Question management templates
│   ├── testspecs/          # Template management templates
│   └── exams/              # Exam interface templates
├── static/                 # Static files
├── media/                  # User uploads
├── requirements.txt        # Python dependencies
├── pyproject.toml          # uv configuration
└── manage.py               # Django management script
```

## 🚀 Quick Start

### Prerequisites
- Python 3.11 or higher
- uv package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd EXAMTOS
   ```

2. **Set up Python environment with uv**
   ```bash
   uv venv
   uv pip install -r requirements.txt
   ```

3. **Configure environment variables**
   ```bash
   # Create .env file
   DEBUG=True
   SECRET_KEY=your-secret-key-here
   ALLOWED_HOSTS=localhost,127.0.0.1,testserver
   ```

4. **Initialize database**
   ```bash
   uv run python manage.py migrate
   uv run python manage.py createsuperuser
   ```

5. **Load sample data (optional)**
   ```bash
   # Populate with general sample data
   uv run python manage.py populate_exams
   
   # Populate with Criminology-specific data
   uv run python manage.py populate_criminology
   uv run python manage.py populate_criminology_templates
   uv run python manage.py add_more_criminology_questions
   uv run python manage.py generate_criminology_exams
   uv run python manage.py generate_criminology_tokens
   ```

6. **Start development server**
   ```bash
   uv run python manage.py runserver
   ```

7. **Access the application**
   - Main site: http://localhost:8000/
   - Admin panel: http://localhost:8000/admin/

## 🧪 Testing

### Run Test Suite
```bash
# Test API endpoints
uv run python manage.py test_api_endpoints --test-generation
uv run python manage.py test_api_endpoints --test-validation
uv run python manage.py test_api_endpoints --test-tokens

# Test exam interface
uv run python manage.py test_exam_interface --test-interface
uv run python manage.py test_exam_interface --test-navigation
uv run python manage.py test_exam_interface --test-submission

# Create test exam with questions
uv run python manage.py create_test_exam --create
```

### Sample Test Data
```bash
# Clean up test data
uv run python manage.py create_test_exam --cleanup
uv run python manage.py test_api_endpoints --cleanup
```

## 📚 Key Features Documentation

### Question Management
- **Question Types**: Multiple choice, true/false, short answer, essay
- **Metadata**: Topics, Bloom levels, difficulty, points, tags
- **Validation**: Automatic validation of question structure
- **Bulk Operations**: Import/export via management commands

### Template System
- **Specification Matrix**: Define question requirements by topic/Bloom level
- **Validation Engine**: Check feasibility before exam generation
- **Flexible Configuration**: Time limits, question counts, point values
- **Reusable Templates**: Share templates across instructors

### Exam Generation
- **Intelligent Selection**: Algorithm selects appropriate questions
- **Randomization**: Shuffle questions and answer choices
- **Access Control**: Token-based secure access
- **Real-time Delivery**: AJAX-powered interface with auto-save

### Security Features
- **Token-based Access**: Secure, time-limited exam access
- **IP Restrictions**: Optional network-based access control
- **CSRF Protection**: Cross-site request forgery prevention
- **Role-based Permissions**: Instructor/student/admin access levels

## 🎓 Criminology Subject Implementation

EXAMTOS includes a complete implementation for Criminology courses with:

### Topics Covered
- Classical Criminology
- Criminal Law
- Criminal Procedure
- Crime Prevention
- Juvenile Justice
- Forensic Science

### Sample Questions
- 23 Criminology-specific questions covering all major topics
- Multiple question types (MCQ, True/False, Short Answer)
- Questions mapped to Bloom's Taxonomy levels

### Exam Templates
- **Midterm Exam Template**: 13 questions covering core topics
- **Final Exam Template**: 20 questions covering comprehensive material

### Sample Exams
- **Criminology 101 - Midterm Exam**: 90-minute exam
- **Criminology 101 - Final Exam**: 120-minute exam

### Student Access
- Two sample students with credentials
- Token-based access to exams
- Secure exam delivery system

To populate the system with Criminology data, run:
```bash
uv run python manage.py populate_criminology
uv run python manage.py populate_criminology_templates
uv run python manage.py add_more_criminology_questions
uv run python manage.py generate_criminology_exams
uv run python manage.py generate_criminology_tokens
```

## 🔧 Configuration

### Environment Variables
```bash
# .env file
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1,testserver
DATABASE_URL=sqlite:///db.sqlite3  # Optional: use PostgreSQL in production
```

### Django Settings
Key settings in `EXAMTOS/settings.py`:
- **INSTALLED_APPS**: All project apps and dependencies
- **MIDDLEWARE**: Security and authentication middleware
- **DATABASES**: SQLite configuration (easily changed to PostgreSQL)
- **STATIC_FILES**: Tailwind CSS and static file handling

## 📊 Database Schema

### Core Models
- **User**: Custom user model with role support
- **Question**: Question bank with metadata
- **Topic**: Hierarchical topic organization
- **BloomLevel**: Cognitive taxonomy levels
- **TestTemplate**: Exam specification templates
- **Exam**: Generated exam instances
- **ExamAttempt**: Student exam sessions
- **AttemptItem**: Individual question responses

### Relationships
- Questions belong to Topics and BloomLevels
- Templates define specification matrices
- Exams are generated from Templates
- Attempts track student progress
- AttemptItems store individual responses

## 🚀 Deployment

### Production Considerations
1. **Database**: Migrate to PostgreSQL for production
2. **Static Files**: Configure proper static file serving
3. **Security**: Update SECRET_KEY and security settings
4. **Environment**: Use production-grade WSGI server
5. **Monitoring**: Add logging and error tracking

### Docker Support (Future)
```dockerfile
# Dockerfile template for containerization
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "EXAMTOS.wsgi:application"]
```

## 🤝 Contributing

### Development Workflow
1. Create feature branch from main
2. Implement changes with tests
3. Run test suite to ensure quality
4. Submit pull request with documentation

### Code Standards
- **PEP 8**: Python code formatting
- **Django Best Practices**: Follow Django conventions
- **Documentation**: Comprehensive docstrings and comments
- **Testing**: Unit tests for all new features

## 📝 API Documentation

### Exam Generation API
```bash
POST /api/exams/generate/
{
    "template_id": "uuid",
    "title": "Exam Title",
    "description": "Exam Description"
}
```

### Token Management API
```bash
POST /api/exams/generate-tokens/
{
    "exam_id": "uuid",
    "students": [
        {"email": "student@example.com", "name": "Student Name", "id": "123"}
    ],
    "expires_in_hours": 24
}
```

### Validation API
```bash
POST /api/exams/validate-template/
{
    "template_id": "uuid"
}
```


### Getting Help
- **Documentation**: Check this README and code comments
- **Issues**: Create GitHub issues for bugs and feature requests
- **Testing**: Use provided test commands to verify functionality

### Troubleshooting
- **Database Issues**: Run `uv run python manage.py migrate`
- **Static Files**: Run `uv run python manage.py collectstatic`
- **Permissions**: Check user roles and permissions
- **API Errors**: Verify token validity and request format

---

## 📋 Development Status

### Completed Tasks ✅
1. **Project Setup & Architecture** - Django project with modern tooling
2. **User Management System** - Authentication and role-based access
3. **Test Bank Management** - Question CRUD with advanced features
4. **Test Specifications** - Template system with validation
5. **Exam Generation Engine** - Intelligent exam creation
6. **Exam Delivery Interface** - Student exam taking system
7. **API Endpoints** - RESTful APIs for all operations
8. **Criminology Implementation** - Complete subject-specific implementation

### Current State
The system is **production-ready** with all core features implemented and tested. The exam platform provides a complete solution for online assessment with modern UI/UX and robust security.
---

**EXAMTOS** - Professional Online Examination Platform
*Built with Django, designed for education, secured for the future.*