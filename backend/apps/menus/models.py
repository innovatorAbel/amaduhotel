"""Display-only Restaurant and Room-Service digital menu models.

No cart, order, payment, or checkout models exist in V1.
"""

from decimal import Decimal

from django.db import models
from django.db.models import Q


class Menu(models.Model):
    """Top-level digital menu (Restaurant or Room Service)."""

    class MenuType(models.TextChoices):
        RESTAURANT = "RESTAURANT", "Restaurant Menu"
        ROOM_SERVICE = "ROOM_SERVICE", "Room-Service Menu"

    menu_type = models.CharField(max_length=32, choices=MenuType.choices, unique=True)
    title = models.CharField(max_length=120)
    description = models.TextField(blank=True, default="")
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "menus"
        verbose_name = "Digital Menu"
        verbose_name_plural = "Digital Menus"

    def __str__(self) -> str:
        return self.title


class MenuCategory(models.Model):
    """Category section inside a digital menu."""

    menu = models.ForeignKey(
        Menu,
        on_delete=models.PROTECT,
        related_name="categories",
    )
    name = models.CharField(max_length=120)
    description = models.CharField(max_length=255, blank=True, default="")
    display_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "menu_categories"
        verbose_name = "Menu Category"
        verbose_name_plural = "Menu Categories"
        ordering = ("display_order", "name")
        indexes = [
            models.Index(
                fields=["menu", "is_active", "display_order"],
                name="idx_menucat_menu_order",
            ),
        ]
        constraints = [
            models.UniqueConstraint(
                fields=["menu", "name"],
                name="uq_menucat_menu_name",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.menu.menu_type}: {self.name}"


class MenuItem(models.Model):
    """Display-only menu item with decimal price and visibility controls."""

    menu_category = models.ForeignKey(
        MenuCategory,
        on_delete=models.PROTECT,
        related_name="items",
    )
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True, default="")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=3)
    image = models.CharField(max_length=255, blank=True, default="")
    is_available = models.BooleanField(default=True)
    is_visible = models.BooleanField(default=True)
    display_order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "menu_items"
        verbose_name = "Menu Item"
        verbose_name_plural = "Menu Items"
        ordering = ("display_order", "name")
        indexes = [
            models.Index(
                fields=["menu_category", "is_visible", "is_available", "display_order"],
                name="idx_menuitem_cat_vis_order",
            ),
        ]
        constraints = [
            models.CheckConstraint(
                condition=Q(price__gte=Decimal("0.00")),
                name="chk_mi_price_gte_0",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.name} ({self.price} {self.currency})"
