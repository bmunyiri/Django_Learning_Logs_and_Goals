from django.shortcuts import render,redirect
from .models import Topic, Entry
from .form import Topicform, Entryform


# index view.
def index(request):
    """The Home Page for learning_logs"""
    return render(request, 'learning_logs/index.html')

#Topics view.
def topics(request):
    topics = Topic.objects.all().order_by('date_added')  
    context = {'topics': topics}
    return render(request, 'learning_logs/topics.html', context)


def new_topic(request):
    """add new topic """
    if request.method !='POST':
        #No data submitted 
        form = Topicform()
    else:
        #form data submitted; process data
        form = Topicform(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('learning_logs:topics')

    #Display a blank or invalid form
    context = {'form':form}
    return render(request, 'learning_logs/new_topic.html', context)


def topic(request, topic_id):
    """Show a single topic and all its entries."""
    topic = Topic.objects.get(id=topic_id)
    entries = topic.entry_set.order_by('-date_added')
    context = {'topic': topic, 'entries': entries}
    return render(request, 'learning_logs/topic.html', context)

def new_entry(request, topic_id):
    """Add a new entry to a particular topic"""
    topic = Topic.objects.get(id=topic_id)
    
    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = Entryform()
    else:
        # POST data submitted; process data
        form = Entryform(data=request.POST)
        if form.is_valid():
            new_entry = form.save(commit=False)
            new_entry.topic = topic
            new_entry.save()
            return redirect('learning_logs:topic', topic_id=topic_id)
            
    # Display a blank or invalid form.
    context = {'topic': topic, 'form': form}
    # FIXED: Added the context variable and fixed the typo in 'learning_logs'
    return render(request, 'learning_logs/new_entry.html', context)



def edit_entry(request, entry_id):
    """Edit an existing entry."""
    entry = Entry.objects.get(id=entry_id)
    topic = entry.topic

    if request.method != 'POST':
        # Initial request; pre-fill form with the current entry
        form = Entryform(instance=entry)
    else:
        # POST data submitted; process data.
        form = Entryform(instance=entry, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('learning_logs:topic', topic_id=topic.id)
    context = {'entry': entry, 'topic': topic, 'form': form}
    return render(request, 'learning_logs/edit_entry.html', context)
