from django.urls import path
from . import views

urlpatterns = [
    path('', views.standard_list, name='standard_list'),
    path('<int:id>/', views.standard_detail, name='standard_detail'),
]