"""Editable public page content, permission-gated gallery, and verified testimonials."""

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


class PageContent(models.Model):
    """Editable content section for public website pages."""

    page_key = models.CharField(max_length=64)
    section_key = models.CharField(max_length=64)
    heading = models.CharField(max_length=200, blank=True, default="")
    body = models.TextField(blank=True, default="")
    is_published = models.BooleanField(default=True)
    display_order = models.IntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "page_contents"
        verbose_name = "Page Content"
        verbose_name_plural = "Page Contents"
        ordering = ("page_key", "display_order")
        indexes = [
            models.Index(
                fields=["page_key", "is_published", "display_order"],
                name="idx_pagecontent_key_pub",
            ),
        ]
        constraints = [
            models.UniqueConstraint(
                fields=["page_key", "section_key"],
                name="uq_pagecontent_page_section",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.page_key}.{self.section_key}"


class GalleryImage(models.Model):
    """Categorized hotel gallery image gated by permission_granted."""

    class Category(models.TextChoices):
        HOTEL = "HOTEL", "Hotel"
        ROOMS = "ROOMS", "Rooms"
        DINING = "DINING", "Dining"
        FACILITIES = "FACILITIES", "Facilities"

    category = models.CharField(max_length=32, choices=Category.choices, default=Category.HOTEL)
    image = models.CharField(max_length=255)
    caption = models.CharField(max_length=255, blank=True, default="")
    permission_granted = models.BooleanField(default=False)
    is_published = models.BooleanField(default=False)
    display_order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "gallery_images"
        verbose_name = "Gallery Image"
        verbose_name_plural = "Gallery Images"
        ordering = ("display_order", "id")
        indexes = [
            models.Index(
                fields=["category", "is_published", "permission_granted", "display_order"],
                name="idx_gallery_cat_pub",
            ),
        ]

    def clean(self) -> None:
        if self.is_published and not self.permission_granted:
            raise ValidationError("Gallery image cannot be published without permission_granted.")

    def __str__(self) -> str:
        return self.caption or f"{self.category} Image #{self.pk}"


class Testimonial(models.Model):
    """Guest testimonial gated by BOTH is_verified AND permission_granted."""

    guest_name = models.CharField(max_length=150)
    guest_affiliation = models.CharField(max_length=150, blank=True, default="")
    quote = models.TextField()
    attribution_source = models.CharField(max_length=255, blank=True, default="")
    is_verified = models.BooleanField(default=False)
    permission_granted = models.BooleanField(default=False)
    verified_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="verified_testimonials",
    )
    verified_at = models.DateTimeField(null=True, blank=True)
    is_published = models.BooleanField(default=False)
    display_order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "testimonials"
        verbose_name = "Testimonial"
        verbose_name_plural = "Testimonials"
        ordering = ("display_order", "id")
        indexes = [
            models.Index(
                fields=["is_published", "is_verified", "permission_granted", "display_order"],
                name="idx_testim_pub_gates",
            ),
        ]

    def clean(self) -> None:
        if self.is_published and not (self.is_verified and self.permission_granted):
            raise ValidationError(
                "Testimonial cannot be published unless both "
                "is_verified and permission_granted are True."
            )

    def __str__(self) -> str:
        return f"Testimonial — {self.guest_name}"
