from django.db.models import Q
from django.views.generic import ListView, DetailView

from .models import Project, Technology


class ProjectListView(ListView):
    """
    /loyihalar/?q=...&tech=...&page=...
    Hammaga ochiq, faqat is_published=True loyihalarni ko'rsatadi
    (admin/staff foydalanuvchiga chop etilmaganlari ham ko'rinadi).
    """
    model = Project
    template_name = "projects/list.html"
    context_object_name = "projects"
    paginate_by = 9

    def get_queryset(self):
        qs = Project.objects.prefetch_related("tech")
        user = self.request.user
        if not (user and user.is_authenticated and user.is_staff):
            qs = qs.filter(is_published=True)

        query = self.request.GET.get("q")
        if query:
            qs = qs.filter(
                Q(title__icontains=query)
                | Q(description__icontains=query)
                | Q(content__icontains=query)
            )

        tech = self.request.GET.get("tech")
        if tech:
            qs = qs.filter(tech__slug=tech).distinct()

        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["technologies"] = Technology.objects.all()
        context["query"] = self.request.GET.get("q", "")
        context["current_tech"] = self.request.GET.get("tech", "")
        return context


class ProjectDetailView(DetailView):
    """/loyihalar/<slug>/ -> bitta loyihaning to'liq sahifasi."""
    model = Project
    template_name = "projects/detail.html"
    context_object_name = "project"
    slug_field = "slug"
    slug_url_kwarg = "slug"

    def get_queryset(self):
        qs = Project.objects.prefetch_related("tech")
        user = self.request.user
        if not (user and user.is_authenticated and user.is_staff):
            qs = qs.filter(is_published=True)
        return qs
