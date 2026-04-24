from django.urls import path
from .views import AddToCartView, CartDetailView, CartItemDeleteView, CartItemUpdateView

urlpatterns = [
    path('', CartDetailView.as_view(), name='cart_detail'),
    path('add/<int:product_id>/', AddToCartView.as_view(), name='add_to_cart'),
    path('item/<int:pk>/delete/', CartItemDeleteView.as_view(), name='cartitem_delete'),
    path('item/<int:pk>/update/', CartItemUpdateView.as_view(), name='cartitem_update'),
]