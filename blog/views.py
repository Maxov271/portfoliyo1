from django.db.models import F, Q
from django.views.generic import ListView, DetailView

from .models import Blog, BlogType


class BlogListView(ListView):
    """
    /blog/?q=...&type=...&page=...
    Hammaga ochiq, faqat is_published=True postlarni ko'rsatadi
    (admin/staff foydalanuvchiga chop etilmaganlari ham ko'rinadi).
    """
    model = Blog
    template_name = "blog/list.html"
    context_object_name = "blogs"
    paginate_by = 6

    def get_queryset(self):
        qs = Blog.objects.select_related("type")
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

        blog_type = self.request.GET.get("type")
        if blog_type:
            qs = qs.filter(type__slug=blog_type)

        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["types"] = BlogType.objects.all()
        context["query"] = self.request.GET.get("q", "")
        context["current_type"] = self.request.GET.get("type", "")
        return context


class BlogDetailView(DetailView):
    """/blog/<slug>/ -> bitta post (ochilganda ko'rishlar soni +1 oshadi)."""
    model = Blog
    template_name = "blog/detail.html"
    context_object_name = "blog"
    slug_field = "slug"
    slug_url_kwarg = "slug"

    def get_queryset(self):
        qs = Blog.objects.select_related("type")
        user = self.request.user
        if not (user and user.is_authenticated and user.is_staff):
            qs = qs.filter(is_published=True)
        return qs

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        Blog.objects.filter(pk=obj.pk).update(views=F("views") + 1)
        obj.refresh_from_db()
        return obj
