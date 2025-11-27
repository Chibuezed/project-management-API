from django.urls import path
from .views import *

urlpatterns = [
    path("projects/", ProjectListCreateView.as_view()),
    path("projects/<int:pk>/", ProjectDetailView.as_view()),
    
    path("projects/<int:project_id>/tasks/", TaskListCreateView.as_view()),
    path("tasks/<int:pk>/", TaskDetailView.as_view()),

    path("tasks/<int:task_id>/comment/", CommentCreateView.as_view()),
]
