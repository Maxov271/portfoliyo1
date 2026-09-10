from django.db.models import Count, Q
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
        qs = Blog.objects.select_related("type").for_user(self.request.user)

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
        # Faqat chop etilgan posti bor turkumlar
        context["types"] = (
            BlogType.objects.annotate(
                n=Count("blogs", filter=Q(blogs__is_published=True))
            ).filter(n__gt=0)
        )
        context["recent_posts"] = (
            Blog.objects.for_user(self.request.user).select_related("type")[:4]
        )
        context["query"] = self.request.GET.get("q", "")
        context["current_type"] = self.request.GET.get("type", "")
        context["total_count"] = self.get_queryset().count()
        return context


class BlogDetailView(DetailView):
    """/blog/<slug>/ -> bitta post."""
    model = Blog
    template_name = "blog/detail.html"
    context_object_name = "blog"
    slug_field = "slug"
    slug_url_kwarg = "slug"

    def get_queryset(self):
        return Blog.objects.select_related("type").for_user(self.request.user)

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        self._count_view(obj)
        return obj

    def _count_view(self, obj):
        """Ko'rishlar sonini oshiradi — sessiyada bir marta, staff hisobga olinmaydi."""
        user = self.request.user
        if user.is_authenticated and user.is_staff:
            return
        seen = self.request.session.get("blog_seen", [])
        if obj.pk in seen:
            return
        Blog.objects.filter(pk=obj.pk).update(views=obj.views + 1)
        obj.views += 1
        seen.append(obj.pk)
        self.request.session["blog_seen"] = seen[-50:]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        obj = self.object
        siblings = Blog.objects.for_user(self.request.user)

        context["prev_post"] = (
            siblings.filter(created_at__lt=obj.created_at).order_by("-created_at").first()
        )
        context["next_post"] = (
            siblings.filter(created_at__gt=obj.created_at).order_by("created_at").first()
        )

        related = siblings.exclude(pk=obj.pk)
        if obj.type_id:
            related = related.filter(type_id=obj.type_id)
        context["related_posts"] = related.select_related("type")[:3]

        context["recent_posts"] = (
            siblings.exclude(pk=obj.pk).select_related("type")[:4]
        )
        context["types"] = (
            BlogType.objects.annotate(
                n=Count("blogs", filter=Q(blogs__is_published=True))
            ).filter(n__gt=0)
        )
        return context
