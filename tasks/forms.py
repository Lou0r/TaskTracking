
from django import forms
from .models import Task, Comment


class TaskForm(forms.ModelForm):

    class Meta:
        model = Task

        fields = [
            'title',
            'description',
            'status',
            'priority',
            'due_date',
        ]

        labels = {
            'title': 'Название задания',
            'description': 'Описание задания',
            'status': 'Статус',
            'priority': 'Приоритет',
            'due_date': 'Срок выполнения',
        }

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите название задания',
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Опишите задание',
            }),

            'status': forms.Select(attrs={
                'class': 'form-select',
            }),

            'priority': forms.Select(attrs={
                'class': 'form-select',
            }),

            'due_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
            }),
        }


# Форма создания комментария
class CommentForm(forms.ModelForm):

    class Meta:
        model = Comment

        fields = ['content']

        labels = {
            'content': 'Ваш комментарий',
        }

        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Напишите комментарий...',
            }),
        }


# Форма фильтрации заданий
class TaskFilterForm(forms.Form):

    status = forms.ChoiceField(
        choices=[('', 'Все статусы')] + list(Task.Status.choices),
        required=False,
        label='Статус',
        widget=forms.Select(attrs={
            'class': 'form-select',
        })
    )

    priority = forms.ChoiceField(
        choices=[('', 'Все приоритеты')] + list(Task.Priority.choices),
        required=False,
        label='Приоритет',
        widget=forms.Select(attrs={
            'class': 'form-select',
        })
    )

    due_date = forms.DateField(
        required=False,
        label='Срок выполнения',
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date',
        })
    )
