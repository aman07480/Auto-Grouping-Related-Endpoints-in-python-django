from django.urls import path
from .views import (
    ProductListView,
    ProductDetailView,
    OrderCreateView,
    OrderHistoryView,
    EndpointGroupsView
)

urlpatterns = [
    path("products/", ProductListView.as_view()),
    path("products/detail/", ProductDetailView.as_view()),

    path("orders/create/", OrderCreateView.as_view()),
    path("orders/history/", OrderHistoryView.as_view()),

    path("endpoint-groups/", EndpointGroupsView.as_view()),
]
