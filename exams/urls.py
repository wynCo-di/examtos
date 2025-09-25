from django.urls import path
from . import views
from .person_detection import detect_person_api

app_name = 'exams'

urlpatterns = [
    path('dashboard/', views.student_dashboard, name='student_dashboard'),
    path('generate/', views.generate_exam_page, name='generate_exam'),
    path('generate/process/', views.generate_exam, name='generate_exam_process'),
    path('generate/validate/', views.validate_template_for_generation, name='validate_template_for_generation'),
    path('delete/<int:exam_id>/', views.delete_exam, name='delete_exam'),
    path('tokens/', views.generate_tokens_page, name='generate_tokens_page'),
    path('tokens/generate/', views.generate_exam_tokens, name='generate_exam_tokens'),
    path('tokens/list/', views.list_exam_tokens, name='list_exam_tokens'),
    path('tokens/delete/<int:token_id>/', views.delete_exam_token, name='delete_exam_token'),
    path('tokens/bulk-delete/', views.bulk_delete_exam_tokens, name='bulk_delete_exam_tokens'),
    path('tokens/check/<int:exam_id>/', views.check_existing_tokens, name='check_existing_tokens'),
    path('generate-tokens/', views.generate_tokens, name='generate_tokens'),
    path('validate-template/', views.validate_template_api, name='validate_template_api'),
    path('enter-token/', views.enter_token, name='enter_token'),
    path('access/<str:token>/', views.access_exam, name='access_exam'),
    path('take/<int:attempt_id>/', views.take_exam, name='take_exam'),
    path('results/<int:attempt_id>/', views.exam_results, name='exam_results'),
    path('my-exams/', views.student_exams, name='student_exams'),
    path('my-tokens/', views.student_my_tokens, name='student_my_tokens'),
    path('performance/', views.student_performance, name='student_performance'),
    path('history/', views.student_history, name='student_history'),
    # Instructor views for exam submissions
    path('submissions/', views.exam_submissions_list, name='exam_submissions_list'),
    path('submissions/<int:attempt_id>/', views.view_submission, name='view_submission'),
    path('submissions/<int:exam_id>/all/', views.all_exam_submissions, name='all_exam_submissions'),
    path('submissions/<int:exam_id>/export/', views.export_exam_results, name='export_exam_results'),
    # Item Analysis
    path('analysis/<int:exam_id>/', views.item_analysis, name='item_analysis'),
    path('analysis/<int:exam_id>/export/', views.export_item_analysis, name='export_item_analysis'),
    path('analysis/<int:exam_id>/export/pdf/', views.export_item_analysis_pdf, name='export_item_analysis_pdf'),
    # Analytics and Reports
    path('analytics/', views.analytics_dashboard, name='analytics_dashboard'),
    path('reports/generate/', views.generate_report, name='generate_report'),
    path('reports/download/<str:report_type>/', views.download_report, name='download_report'),
    # Print/Export functionality
    path('print/<int:exam_id>/', views.print_exam_pdf, name='print_exam_pdf'),
    # Person Detection API
    path('api/detect-person/', detect_person_api, name='detect_person_api'),
]