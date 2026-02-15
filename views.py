from rest_framework.views import APIView
from rest_framework.response import Response
from .decorator import auto_group
from .registry import ENDPOINT_REGISTRY


@auto_group("products")
class ProductListView(APIView):
    def get(self, request):
        return Response({"msg": "Product list"})


@auto_group("products")
class ProductDetailView(APIView):
    def get(self, request):
        return Response({"msg": "Product detail"})


@auto_group("orders")
class OrderCreateView(APIView):
    def post(self, request):
        return Response({"msg": "Order created"})


@auto_group("orders")
class OrderHistoryView(APIView):
    def get(self, request):
        return Response({"msg": "Order history"})


class EndpointGroupsView(APIView):
    """
    Show all auto-grouped endpoints
    """

    def get(self, request):
        return Response(ENDPOINT_REGISTRY)


from rest_framework.decorators import api_view
from rest_framework.response import Response
from .registry import ENDPOINT_REGISTRY


@api_view(["GET"])
def endpoint_group_stats(request):
    """
    Returns:
    - Total groups
    - Total endpoints
    - Endpoint count per group
    - Optional filtering by ?group=
    """

    group_filter = request.GET.get("group")

    if group_filter:
        endpoints = ENDPOINT_REGISTRY.get(group_filter, [])
        return Response({
            "group": group_filter,
            "total_endpoints": len(endpoints),
            "endpoints": endpoints
        })

    total_groups = len(ENDPOINT_REGISTRY)
    total_endpoints = sum(len(v) for v in ENDPOINT_REGISTRY.values())

    group_details = {
        group: {
            "count": len(endpoints),
            "endpoints": sorted(endpoints)
        }
        for group, endpoints in ENDPOINT_REGISTRY.items()
    }

    return Response({
        "total_groups": total_groups,
        "total_endpoints": total_endpoints,
        "groups": group_details
    })
