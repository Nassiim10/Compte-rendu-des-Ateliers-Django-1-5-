from django.urls import path
from .views import ProductListView, ProductDetailView

urlpatterns = [
    path('', ProductListView.as_view(), name='product_list'),
    path('category/<int:category_id>/', ProductListView.as_view(), name='product_category'),
    path('<int:pk>/', ProductDetailView.as_view(), name='product_detail'),
]