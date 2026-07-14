from django.db.models import Prefetch, Q
from django.shortcuts import get_object_or_404, render

from .models import Category, Product


def _visible_products():
    return Product.objects.filter(is_active=True).select_related(
        "category"
    ).prefetch_related("images")


def home(request):
    categories = Category.objects.all()
    featured = _visible_products().filter(is_featured=True)[:8]
    if not featured:
        featured = _visible_products()[:8]
    return render(request, "store/home.html", {
        "categories": categories,
        "featured_products": featured,
    })


def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = _visible_products().filter(category=category)
    return render(request, "store/category.html", {
        "category": category,
        "products": products,
    })


def product_detail(request, slug):
    product = get_object_or_404(
        Product.objects.select_related("category").prefetch_related(
            "images", "specifications"
        ),
        slug=slug,
        is_active=True,
    )
    spec_groups = {}
    for spec in product.specifications.all():
        spec_groups.setdefault(spec.group or "General", []).append(spec)
    related = (
        _visible_products()
        .filter(category=product.category)
        .exclude(pk=product.pk)[:4]
    )
    return render(request, "store/product_detail.html", {
        "product": product,
        "spec_groups": spec_groups,
        "related_products": related,
    })


def search(request):
    query = request.GET.get("q", "").strip()
    products = Product.objects.none()
    if query:
        products = _visible_products().filter(
            Q(name__icontains=query)
            | Q(model_number__icontains=query)
            | Q(short_description__icontains=query)
            | Q(category__name__icontains=query)
        )
    return render(request, "store/search.html", {
        "query": query,
        "products": products,
    })
