from django.urls import path
from . import views
urlpatterns = [
    path('',views.funct,name='index'),
    path('/create',views.createApplicant,name='create'),
    path('/viewSearch',views.search,name='search'),
    path('/delete',views.delete,name='delete'),
    path('/applicants',views.showApplicant,name='applicants'),
]