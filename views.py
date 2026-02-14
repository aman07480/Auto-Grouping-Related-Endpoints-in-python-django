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
