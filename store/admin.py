from django.contrib import admin
from django.db.models import F
from django.utils.html import format_html

from .models import Category, Product, ProductImage, Specification

admin.site.site_header = "AWAD HOME — Store Administration"
admin.site.site_title = "AWAD HOME Admin"
admin.site.index_title = "Stock & Product Management"


class StockStatusFilter(admin.SimpleListFilter):
    title = "stock status"
    parameter_name = "stock_status"

    def lookups(self, request, model_admin):
        return [
            ("in", "In stock"),
            ("low", "Low stock"),
            ("out", "Out of stock"),
        ]

    def queryset(self, request, queryset):
        if self.value() == "out":
            return queryset.filter(stock_quantity=0)
        if self.value() == "low":
            return queryset.filter(
                stock_quantity__gt=0,
                stock_quantity__lte=F("low_stock_threshold"),
            )
        if self.value() == "in":
            return queryset.filter(
                stock_quantity__gt=F("low_stock_threshold")
            )
        return queryset


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    fields = ("preview", "image", "alt_text", "is_main", "order")
    readonly_fields = ("preview",)

    @admin.display(description="Preview")
    def preview(self, obj):
        if obj.pk and obj.image:
            return format_html(
                '<img src="{}" style="height:60px;border-radius:6px;" />',
                obj.image.url,
            )
        return "—"


class SpecificationInline(admin.TabularInline):
    model = Specification
    extra = 3
    fields = ("group", "name", "value", "order")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("icon", "name", "tagline", "order", "product_count")
    list_display_links = ("name",)
    list_editable = ("order",)
    prepopulated_fields = {"slug": ("name",)}

    @admin.display(description="Products")
    def product_count(self, obj):
        return obj.products.count()


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "thumbnail",
        "name",
        "model_number",
        "category",
        "price",
        "stock_badge",
        "stock_quantity",
        "is_featured",
        "is_active",
    )
    list_display_links = ("thumbnail", "name")
    list_editable = ("price", "stock_quantity", "is_featured", "is_active")
    list_filter = (StockStatusFilter, "category", "is_active", "is_featured")
    search_fields = ("name", "model_number", "short_description")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [ProductImageInline, SpecificationInline]
    list_per_page = 25
    actions = ["mark_out_of_stock", "mark_featured", "unmark_featured"]

    fieldsets = (
        ("Product", {
            "fields": (
                "category", "name", "slug", "model_number",
                "short_description", "description",
            )
        }),
        ("Pricing", {"fields": ("price", "old_price")}),
        ("Stock", {"fields": ("stock_quantity", "low_stock_threshold")}),
        ("Visibility", {"fields": ("is_featured", "is_active")}),
    )

    @admin.display(description="Photo")
    def thumbnail(self, obj):
        image = obj.main_image
        if image:
            return format_html(
                '<img src="{}" style="height:44px;width:44px;'
                'object-fit:cover;border-radius:8px;" />',
                image.image.url,
            )
        return "—"

    @admin.display(description="Stock status")
    def stock_badge(self, obj):
        colors = {"in": "#1a9e4b", "low": "#e8a020", "out": "#d5382f"}
        return format_html(
            '<span style="background:{};color:#fff;padding:2px 10px;'
            'border-radius:999px;font-size:11px;font-weight:600;">{}</span>',
            colors[obj.stock_status],
            obj.stock_label,
        )

    @admin.action(description="Mark selected products as out of stock")
    def mark_out_of_stock(self, request, queryset):
        updated = queryset.update(stock_quantity=0)
        self.message_user(request, f"{updated} product(s) marked out of stock.")

    @admin.action(description="Feature selected products on the home page")
    def mark_featured(self, request, queryset):
        queryset.update(is_featured=True)

    @admin.action(description="Remove selected products from featured")
    def unmark_featured(self, request, queryset):
        queryset.update(is_featured=False)
