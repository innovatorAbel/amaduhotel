"""Allow-listed ordering filter rejecting unsupported or sensitive field names."""

from rest_framework.exceptions import ValidationError
from rest_framework.filters import OrderingFilter


class AllowlistedOrderingFilter(OrderingFilter):
    """Strict OrderingFilter that rejects any ordering field not explicitly allow-listed."""

    def get_ordering(self, request, queryset, view):
        params = request.query_params.get(self.ordering_param)
        if not params:
            return self.get_default_ordering(view)

        allowed = {
            field
            for field, _ in (
                self.get_valid_fields(queryset, view, {"request": request, "view": view}) or []
            )
        }
        requested = [item.strip() for item in params.split(",") if item.strip()]
        invalid = [item for item in requested if item.removeprefix("-") not in allowed]
        if invalid:
            raise ValidationError(
                {
                    self.ordering_param: [
                        f"Unsupported ordering field(s): {', '.join(invalid)}."
                    ]
                }
            )
        return requested
