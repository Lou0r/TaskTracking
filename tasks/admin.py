from django.contrib import admin
from .models import Task, Comment


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'author',
        'status',
        'priority',
        'due_date',
        'created_at',
    )

    list_filter = (
        'status',
        'priority',
        'due_date',
    )

    search_fields = (
        'title',
        'description',
        'author__username',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = (
        'task',
        'author',
        'created_at',
    )

    search_fields = (
        'content',
        'author__username',
        'task__title',
    )

    readonly_fields = ('created_at',)