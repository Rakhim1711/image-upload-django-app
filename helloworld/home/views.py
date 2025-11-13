from django.shortcuts import render, redirect
from .forms import PhotoForm
from .models import Photo
from django.http import HttpResponse


# Create your views here.
def hello(request):
    return render(request, 'home/index.html')
def upload_photo(request):
    if request.method == 'POST':
        form= PhotoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('upload_photo')
    else:
        form=PhotoForm()
    photos= Photo.objects.all().order_by('-uploaded_at')
    return render(request, 'home/upload.html', {'form': form, 'photos': photos})

