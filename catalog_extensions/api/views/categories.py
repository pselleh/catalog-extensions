"""Public, active catalog taxonomy for catalog navigation."""

from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from catalog_extensions.models.category import CatalogCategory


class CatalogCategoryListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        categories = list(CatalogCategory.objects.filter(
            is_active=True,
        ).select_related("parent"))
        roots = {category.pk for category in categories if category.parent_id is None}
        results = [
            {
                "key": category.key,
                "name": category.name,
                "description": category.description,
                "display_order": category.display_order,
                "parent_key": category.parent.key if category.parent_id else None,
            }
            for category in categories
            if category.parent_id is None or category.parent_id in roots
        ]
        return Response({"count": len(results), "results": results})
