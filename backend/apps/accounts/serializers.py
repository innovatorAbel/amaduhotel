"""Serializers for staff authentication and current-user profile."""

from rest_framework import serializers

from apps.accounts.models import User


class LoginSerializer(serializers.Serializer):
    """Accepts username or email plus password; ignores any client-supplied role."""

    identifier = serializers.CharField(max_length=254, trim_whitespace=True)
    password = serializers.CharField(write_only=True, trim_whitespace=False)


class CurrentStaffSerializer(serializers.ModelSerializer):
    """Read-only authenticated staff profile (never exposes password hash or tokens)."""

    class Meta:
        model = User
        fields = ("id", "username", "email", "full_name", "role")
        read_only_fields = fields
