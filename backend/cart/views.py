from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import DeleteView, DetailView, UpdateView
from .forms import CartItemUpdateForm
from .models import Cart, CartItem
from products.models import Product


class AddToCartView(View):
    def get(self, request, product_id):
        product = get_object_or_404(Product, id=product_id)

        cart, created = Cart.objects.get_or_create(id=1)
        item, item_created = CartItem.objects.get_or_create(cart=cart, product=product)

        if not item_created:
            item.quantity += 1
            item.save()

        return redirect('cart_detail')


class CartDetailView(DetailView):
    model = Cart
    template_name = 'cart/detail_cart.html'
    context_object_name = 'cart'

    def get_object(self, queryset=None):
        cart, created = Cart.objects.get_or_create(id=1)
        return cart

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        items = CartItem.objects.filter(cart=self.object).select_related('product')
        for item in items:
            item.subtotal = item.product.price * item.quantity
        context['items'] = items
        context['total'] = sum(item.subtotal for item in items)
        return context


class CartItemDeleteView(DeleteView):
    model = CartItem
    template_name = 'cart/cartitem_delete.html'
    success_url = reverse_lazy('cart_detail')


class CartItemUpdateView(UpdateView):
    model = CartItem
    form_class = CartItemUpdateForm
    template_name = 'cart/cartitem_form.html'
    success_url = reverse_lazy('cart_detail')
