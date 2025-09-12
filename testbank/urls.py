from django.urls import path
from . import views

app_name = 'testbank'

urlpatterns = [
    path('questions/', views.question_list, name='question_list'),
    path('questions/create/', views.create_question, name='create_question'),
    path('questions/<int:question_id>/', views.question_detail, name='question_detail'),
    path('questions/<int:question_id>/edit/', views.edit_question, name='edit_question'),
    path('topics/', views.topic_list, name='topic_list'),
    path('bloom-levels/', views.bloom_level_list, name='bloom_level_list'),
]