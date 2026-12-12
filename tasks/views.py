
from django.urls import reverse_lazy, reverse
from django.shortcuts import get_object_or_404
from django.contrib.auth.mixins import (
    LoginRequiredMixin,
    UserPassesTestMixin,
)
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from .models import Task, Comment
from .forms import TaskForm, CommentForm, TaskFilterForm


# Получение заданий, доступных текущему пользователю
def get_accessible_tasks(user):

    if user.is_staff:
        return Task.objects.all()

    return Task.objects.filter(author=user)


# Список только доступных заданий с фильтрацией
class TaskListView(LoginRequiredMixin, ListView):
    model = Task
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'
    ordering = ['-created_at']

    def get_queryset(self):
        queryset = get_accessible_tasks(self.request.user)

        self.filter_form = TaskFilterForm(self.request.GET)

        if self.filter_form.is_valid():

            status = self.filter_form.cleaned_data.get('status')
            priority = self.filter_form.cleaned_data.get('priority')
            due_date = self.filter_form.cleaned_data.get('due_date')

            if status:
                queryset = queryset.filter(status=status)

            if priority:
                queryset = queryset.filter(priority=priority)

            if due_date:
                queryset = queryset.filter(due_date=due_date)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['filter_form'] = getattr(
            self,
            'filter_form',
            TaskFilterForm()
        )

        return context


# Подробная информация только о доступном задании
class TaskDetailView(LoginRequiredMixin, DetailView):
    model = Task
    template_name = 'tasks/task_detail.html'
    context_object_name = 'task'

    def get_queryset(self):
        return get_accessible_tasks(self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['comment_form'] = CommentForm()
        context['comments'] = self.object.comments.select_related(
            'author'
        ).all()

        return context


# Создание задания
class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'
    success_url = reverse_lazy('tasks:list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


# Редактирование только своего задания или задания администратором
class TaskUpdateView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    UpdateView
):
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'
    context_object_name = 'task'
    success_url = reverse_lazy('tasks:list')

    def get_queryset(self):
        return get_accessible_tasks(self.request.user)

    def test_func(self):
        task = self.get_object()

        return (
            task.author == self.request.user
            or self.request.user.is_staff
        )


# Удаление только своего задания или задания администратором
class TaskDeleteView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    DeleteView
):
    model = Task
    template_name = 'tasks/task_confirm_delete.html'
    context_object_name = 'task'
    success_url = reverse_lazy('tasks:list')

    def get_queryset(self):
        return get_accessible_tasks(self.request.user)

    def test_func(self):
        task = self.get_object()

        return (
            task.author == self.request.user
            or self.request.user.is_staff
        )


# Добавление комментария к доступному заданию
class CommentCreateView(LoginRequiredMixin, CreateView):
    model = Comment
    form_class = CommentForm
    template_name = 'tasks/task_detail.html'

    def get_task(self):
        return get_object_or_404(
            get_accessible_tasks(self.request.user),
            pk=self.kwargs['pk']
        )

    def form_valid(self, form):
        task = self.get_task()

        form.instance.task = task
        form.instance.author = self.request.user

        return super().form_valid(form)

    def get_success_url(self):
        return reverse(
            'tasks:detail',
            kwargs={'pk': self.kwargs['pk']}
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        task = self.get_task()

        context['task'] = task
        context['comments'] = task.comments.select_related(
            'author'
        ).all()

        context['comment_form'] = context.get(
            'form',
            CommentForm()
        )

        return context
