from django.shortcuts import render
from django.http import HttpResponse
import json


def home(request):
    return render(request, 'index.html')


def get_summary(request):
    if request.method == "POST":
        youtube_url = request.POST.get('youtube_url')
        
        # Placeholder logic
        summary = f"This is a short summary of the video from: {youtube_url}"

        # HTMX response – just return raw HTML
        return HttpResponse(f"""
            <h5>Summary:</h5>
            <p>{summary}</p>
        """)
