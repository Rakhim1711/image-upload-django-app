from django.urls import path
from .views import hello
from .views import upload_photo


urlpatterns = [
    path('', hello),
    path('upload/', upload_photo, name='upload_photo')
]