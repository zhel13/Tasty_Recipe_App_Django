from django.urls import path, include

from user_profile import views

urlpatterns = [
    path('create/', views.ProfileCreateView.as_view(), name='create-profile'),
    path('details/', views.ProfileDetailView.as_view(), name='details-profile'),
    path('edit/', views.ProfileUpdateView.as_view(), name='edit-profile'),

    path('delete/', views.DeleteProfileView.as_view(), name='delete-profile'),
]