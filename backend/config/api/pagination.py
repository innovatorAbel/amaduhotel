"""Standard DRF pagination with strict page_size bounds and validation."""

from rest_framework.exceptions import ValidationError
from rest_framework.pagination import PageNumberPagination


class StandardPagination(PageNumberPagination):
    """Consistent pagination: default 25, max 100, rejects invalid page_size values."""

    page_size = 25
    page_size_query_param = "page_size"
    max_page_size = 100

    def get_page_size(self, request):
        raw = request.query_params.get(self.page_size_query_param)
        if raw is None:
            return self.page_size
        try:
            value = int(raw)
        except (TypeError, ValueError) as exc:
            raise ValidationError(
                {self.page_size_query_param: ["Must be a positive integer."]}
            ) from exc
        if value < 1:
            raise ValidationError(
                {self.page_size_query_param: ["Must be greater than or equal to 1."]}
            )
        if value > self.max_page_size:
            raise ValidationError(
                {
                    self.page_size_query_param: [
                        f"Must be less than or equal to {self.max_page_size}."
                    ]
                }
            )
        return value
