from django.urls import path
from todo.views import addTask,markDone,Delete,undo_Task
from .import views


urlpatterns =[
    path('addTask/',addTask, name='addtask'),
    path('markDone/<int:pk>/', markDone, name ='markDone'),
    path('delete/<int:pk>/',Delete, name='Delete'),
    path('undo/<int:pk>/', undo_Task, name='undo_Task'),
    path('edit_task/<int:pk>/', views.edit_task, name='edit_task')
]