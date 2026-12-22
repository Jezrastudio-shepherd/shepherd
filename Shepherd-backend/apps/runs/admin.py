from django.contrib import admin

from .models import Run, RunLog


@admin.register(Run)
class RunAdmin(admin.ModelAdmin):
    list_display = (
        'created_at',
        'updated_at',
        'uuid',
        'completed_file_actions',
        'submitted_answers',
    )
    list_filter = ('created_at', 'updated_at')
    date_hierarchy = 'created_at'


@admin.register(RunLog)
class RunLogAdmin(admin.ModelAdmin):
    list_display = ('created_at', 'updated_at', 'uuid', 'run', 'step', 'log')
    list_filter = ('created_at', 'updated_at', 'run')
    date_hierarchy = 'created_at'