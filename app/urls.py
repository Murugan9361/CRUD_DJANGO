from django.urls import path
from . import views

urlpatterns = [
    path("index/<int:user_id>",views.index),
    path("about/",views.about,name="about"),
    path("home/select/",views.home,name="home")
    # path("")
    
]
