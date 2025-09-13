from django.urls import path
from . import views

app_name = 'testbank'

urlpatterns = [
    # Question URLs
    path('questions/', views.question_list, name='question_list'),
    path('questions/create/', views.create_question, name='create_question'),
    path('questions/<int:question_id>/', views.question_detail, name='question_detail'),
    path('questions/<int:question_id>/edit/', views.edit_question, name='edit_question'),

    # Topic URLs
    path('topics/', views.topic_list, name='topic_list'),
    path('topics/create/', views.create_topic, name='create_topic'),
    path('topics/<int:topic_id>/edit/', views.edit_topic, name='edit_topic'),
    path('topics/<int:topic_id>/delete/', views.delete_topic, name='delete_topic'),

    # Bloom Level URLs
    path('bloom-levels/', views.bloom_level_list, name='bloom_level_list'),
    path('bloom-levels/create/', views.create_bloom_level, name='create_bloom_level'),
    path('bloom-levels/<int:bloom_level_id>/edit/', views.edit_bloom_level, name='edit_bloom_level'),
    path('bloom-levels/<int:bloom_level_id>/delete/', views.delete_bloom_level, name='delete_bloom_level'),
]