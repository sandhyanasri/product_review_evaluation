from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),

    path('single/', views.analyze_single, name='single'),
    path('batch/', views.analyze_batch, name='batch'),
    path('realtime/', views.realtime_view, name='realtime'),

    # REAL-TIME API
    path('api/predict/', views.realtime_predict_api, name='realtime_api'),
]
