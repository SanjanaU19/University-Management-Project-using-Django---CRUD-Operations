from django.urls import path
from . import views

urlpatterns = [
    path('uni12/', views.Uni1,name='uni12'),
    path('university123/', views.Universe1, name='university123'),

    path('showall/', views.Showall, name='showall'),
    path('searchuniversity/', views.Searchuniversity, name='searchuniversity'),

    path('getuniversityupdate/<int:uid>/', views.GetUpdateUniversity, name='getuniversityupdate'),
    path('update/<int:uid>/', views.updateUniversity, name='updateuniversity'),

    path('delete/<int:uid>/', views.DeleteUniversity, name='deleteuniversity'),

    path('loginpage/', views.LoginPage, name='loginpage'),
    path('homepage/', views.Home, name='home'),

    path('logoutpage/', views.Logout, name='logoutpage'),

    path('login1/', views.login1, name='login1'),
]