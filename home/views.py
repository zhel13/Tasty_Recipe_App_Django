from django.views.generic import TemplateView

from user_profile.utils import get_user_profile


class ContextMixin:
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['profile'] = get_user_profile()
        return context


# Create your views here.
class HomePageView(ContextMixin, TemplateView):
    template_name = 'home-page.html'





