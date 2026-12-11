from django.shortcuts import render, redirect
from django.templatetags.static import static
from hub.models import Link 

def home_view(request):
    # Fetch all links from the database
    # Group them by category later in the HTML
    items = Link.objects.all() 
    
    context = {
        'items': items
    }
    return render(request, 'web/index.html', context)


def resume_view(request):
    return redirect(static('web/resume.pdf') + '?v=2026-12d')