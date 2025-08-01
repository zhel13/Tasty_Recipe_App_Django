from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, UpdateView, DeleteView

from home.views import ContextMixin
from recipe.utils import get_recipies
from user_profile.forms import ProfileCreateForm, ProfileUpdateForm
from user_profile.models import Profile
from user_profile.utils import get_user_profile


# Create your views here.
class ProfileCreateView(ContextMixin, CreateView):
    form_class = ProfileCreateForm
    template_name = 'profile_templates/create-profile.html'
    context_object_name = 'profile'
    success_url = reverse_lazy('catalogue')

class ProfileDetailView(ContextMixin, DetailView):
    model = get_user_profile()
    queryset = get_recipies()
    template_name = 'profile_templates/details-profile.html'
    pk_url_kwarg = 'id'


    def get_object(self, queryset=None):
        return get_user_profile()

class ProfileUpdateView(ContextMixin, UpdateView):
    form_class = ProfileUpdateForm
    template_name = 'profile_templates/edit-profile.html'
    pk_url_kwarg = 'id'
    context_object_name = 'profile'
    success_url = reverse_lazy('details-profile')

    def get_object(self, queryset=None):
        return get_user_profile()

    def form_valid(self, form):
        if form.is_valid():
            form.save()
            return super().form_valid(form)

class DeleteProfileView(ContextMixin, DeleteView):
    model = Profile
    template_name = 'profile_templates/delete-profile.html'
    success_url = reverse_lazy('home')

    def get_object(self, queryset=None):
        return get_user_profile()

