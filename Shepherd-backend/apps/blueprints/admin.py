from django.contrib import admin

from .models import Blueprint, Version, BlueprintConfig, ExclusionRule, Question, QuestionChoice, Task


@admin.register(Blueprint)
class BlueprintAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'created_at',
        'updated_at',
        'title',
        'slug',
        'git_url',
        'stack',
        'icon',
    )
    list_filter = ('created_at', 'updated_at')
    search_fields = ('slug',)
    date_hierarchy = 'created_at'


@admin.register(Version)
class VersionAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'created_at',
        'updated_at',
        'blueprint',
        'version',
        'commit_hash',
        'description',
        'major',
        'minor',
        'patch',
    )
    list_filter = ('created_at', 'updated_at', 'blueprint')
    date_hierarchy = 'created_at'


@admin.register(BlueprintConfig)
class BlueprintConfigAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'created_at',
        'updated_at',
        'blueprint_version',
        'template_suffix',
        'subdirectory_name',
        'message_before_copy',
        'message_after_copy',
        'message_before_update',
        'message_after_update',
    )
    list_filter = ('created_at', 'updated_at', 'blueprint_version')
    date_hierarchy = 'created_at'


@admin.register(ExclusionRule)
class ExclusionRuleAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'created_at',
        'updated_at',
        'blueprint_config',
        'condition',
        'excluded_routes',
    )
    list_filter = ('created_at', 'updated_at', 'blueprint_config')
    date_hierarchy = 'created_at'


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'created_at',
        'updated_at',
        'blueprint_config',
        'name',
        'help_text',
        'slug',
        'question_type',
        'is_secret',
    )
    list_filter = (
        'created_at',
        'updated_at',
        'blueprint_config',
        'is_secret',
    )
    search_fields = ('name', 'slug')
    # prepopulated_fields = {'slug': ['name']}
    date_hierarchy = 'created_at'


@admin.register(QuestionChoice)
class QuestionChoiceAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'created_at',
        'updated_at',
        'question',
        'label',
        'value',
    )
    list_filter = ('created_at', 'updated_at', 'question')
    date_hierarchy = 'created_at'


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'created_at',
        'updated_at',
        'blueprint_config',
        'command',
        'when',
        'order',
    )
    list_filter = ('created_at', 'updated_at', 'blueprint_config')
    date_hierarchy = 'created_at'
