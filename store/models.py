from django.db import models
from django.templatetags.static import static
from django.urls import reverse


class Category(models.Model):
    """A Samsung product line sold at AWAD HOME (TVs, fridges, ...)."""

    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    tagline = models.CharField(
        max_length=200, blank=True,
        help_text="Short line shown under the category name.",
    )
    icon = models.CharField(
        max_length=10, blank=True, default="📦",
        help_text="Emoji shown on the category tile (e.g. 📺 ❄️ 🔊).",
    )
    order = models.PositiveIntegerField(
        default=0, help_text="Lower numbers show first."
    )

    class Meta:
        ordering = ["order", "name"]
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("store:category", args=[self.slug])

    @property
    def placeholder_image(self):
        from django.contrib.staticfiles import finders

        candidate = f"img/placeholders/{self.slug}.svg"
        if finders.find(candidate):
            return static(candidate)
        return static("img/placeholders/default.svg")


class Product(models.Model):
    """A single Samsung product with price, stock and specifications."""

    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name="products"
    )
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    model_number = models.CharField(
        max_length=100, blank=True,
        help_text="Samsung model code, e.g. QA65Q8FA.",
    )
    short_description = models.CharField(
        max_length=300, blank=True,
        help_text="One-line pitch shown on product cards.",
    )
    description = models.TextField(blank=True)

    price = models.DecimalField(max_digits=12, decimal_places=2)
    old_price = models.DecimalField(
        max_digits=12, decimal_places=2, null=True, blank=True,
        help_text="Optional: previous price, shown crossed out.",
    )

    stock_quantity = models.PositiveIntegerField(default=0)
    low_stock_threshold = models.PositiveIntegerField(
        default=3,
        help_text="Stock at or below this number is flagged as low stock.",
    )

    is_featured = models.BooleanField(
        default=False, help_text="Featured products appear on the home page."
    )
    is_active = models.BooleanField(
        default=True, help_text="Untick to hide the product from the website."
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-is_featured", "name"]

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("store:product", args=[self.slug])

    # ----- stock helpers --------------------------------------------------
    @property
    def stock_status(self):
        if self.stock_quantity == 0:
            return "out"
        if self.stock_quantity <= self.low_stock_threshold:
            return "low"
        return "in"

    @property
    def stock_label(self):
        return {
            "out": "Out of stock",
            "low": "Low stock",
            "in": "In stock",
        }[self.stock_status]

    # ----- image helpers ----------------------------------------------------
    @property
    def main_image(self):
        return self.images.order_by("-is_main", "order", "id").first()

    @property
    def main_image_url(self):
        image = self.main_image
        if image:
            return image.image.url
        return self.category.placeholder_image

    @property
    def discount_percent(self):
        if self.old_price and self.old_price > self.price:
            return round(100 - (self.price / self.old_price * 100))
        return None


class ProductImage(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="images"
    )
    image = models.ImageField(upload_to="products/%Y/%m/")
    alt_text = models.CharField(max_length=200, blank=True)
    is_main = models.BooleanField(
        default=False, help_text="Main photo shown on cards and lists."
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-is_main", "order", "id"]

    def __str__(self):
        return f"Image for {self.product.name}"


class Specification(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="specifications"
    )
    group = models.CharField(
        max_length=100, blank=True,
        help_text='Optional section, e.g. "Display" or "Dimensions".',
    )
    name = models.CharField(max_length=150)
    value = models.CharField(max_length=300)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.name}: {self.value}"
