from django.shortcuts import render, redirect, get_object_or_404
from .forms import URLForm
from .models import URL
from django.http import HttpResponseRedirect

def home(request):
    short_url = None
    if request.method == 'POST':
        form = URLForm(request.POST)
        if form.is_valid():
            url_instance = form.save()
            short_url = request.build_absolute_uri(f'/{url_instance.short_code}')
    else:
        form = URLForm()
    return render(request, 'home.html', {'form': form, 'short_url': short_url})

def redirect_url(request, short_code):
    url = get_object_or_404(URL, short_code=short_code)
    return HttpResponseRedirect(url.original_url)
