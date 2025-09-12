from django.contrib import admin
from .models import Question, Topic, BloomLevel

@admin.register(BloomLevel)
class BloomLevelAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)

@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ('name', 'parent')
    list_filter = ('parent',)
    search_fields = ('name',)

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('text', 'question_type', 'topic', 'bloom_level', 'difficulty', 'points', 'created_by')
    list_filter = ('question_type', 'topic', 'bloom_level', 'difficulty', 'created_by')
    search_fields = ('text', 'tags')
    readonly_fields = ('created_at', 'updated_at')