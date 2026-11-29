"""Defines Urls for Learning_logs"""
from django.urls import path
from . import views
app_name = 'learning_logs'
urlpatterns = [
    #Home Page
    path('',views.index,name='index'),
    #Topics Page
    path("topics",views.topics, name='topics'),
    #Detail Page for a single topic
    path('new_topic/', views.new_topic, name='new_topic'),
    # Detail page for a single topic.
    path('topics/<int:topic_id>/', views.topic, name='topic'),
    #Page for new Wntry
    path('new_entry/<int:topic_id>/', views.new_entry, name='new_entry'),
    # Page for editing an entry.
    path('edit_entry/<int:entry_id>/', views.edit_entry, name='edit_entry'),

  
    
]