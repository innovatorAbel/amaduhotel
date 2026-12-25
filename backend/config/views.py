"""Health (liveness & readiness) endpoints without exposing internals or credentials."""

import logging

from django.db import DatabaseError, connection
from drf_spectacular.utils import OpenApiResponse, extend_schema
from rest_framework import serializers, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response

logger = logging.getLogger("amadu.health")


class LivenessResponseSerializer(serializers.Serializer):
    status = serializers.CharField()
    service = serializers.CharField()
    api_version = serializers.CharField()


class HealthResponseSerializer(LivenessResponseSerializer):
    database = serializers.CharField()


@extend_schema(responses={200: LivenessResponseSerializer}, tags=["System"])
@api_view(["GET"])
@permission_classes([AllowAny])
def liveness_check(request: Request) -> Response:
    """Lightweight process liveness probe (zero DB queries)."""
    return Response(
        {"status": "ok", "service": "amadu-hotel-api", "api_version": "v1"},
        status=status.HTTP_200_OK,
    )


@extend_schema(
    responses={
        200: HealthResponseSerializer,
        503: OpenApiResponse(response=HealthResponseSerializer, description="Database unavailable"),
    },
    tags=["System"],
)
@api_view(["GET"])
@permission_classes([AllowAny])
def health_check(request: Request) -> Response:
    """Readiness probe verifying database connectivity without leaking internals."""
    db_status = "ok"
    http_status = status.HTTP_200_OK

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
    except DatabaseError:
        logger.warning("Readiness database check failed")
        db_status = "unavailable"
        http_status = status.HTTP_503_SERVICE_UNAVAILABLE

    payload = {
        "status": "ok" if db_status == "ok" else "degraded",
        "service": "amadu-hotel-api",
        "api_version": "v1",
        "database": db_status,
    }
    return Response(payload, status=http_status)
