from multiprocessing import context
from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.


def home_view(request):
    return render(request, "home.html")


class AboutView(TemplateView):
    template_name = "about.html"

    def get_context_data(self, **kwargs):  # new
        context = super().get_context_data(**kwargs)
        context["contact_address"] = "123 Main Street"
        context["phone_number"] = "555-555-5555"
        return context
