from django.urls import path
from .views import complaint_list


urlpatterns = [
    path('complaints/',complaint_list)
]
