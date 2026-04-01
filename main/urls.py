from django.urls import path

from .views import *

urlpatterns = [
    path("", homepage, name="home"),
    path("upload-prescription/", upload_prescription, name="upload-prescription"),
    path("profile-settings/", profile_settings, name="profile-settings"),
    path("orders/", view_orders, name="view-orders"),
    path("orders/<int:order_id>/", order_detail, name="order-detail"),
    path('orders/cancel/<int:order_id>/', cancel_order, name='cancel-order'),
    path("prescriptions/", view_prescriptions, name="prescription"),

    path("order/success", order_success, name="order-success"),

    path("shop/", ShopGrid.as_view(), name="shop"),
    path("shop/<int:pk>", ProductDetail.as_view(), name="product-detail"),
    path('shop/add-to-cart/', add_to_cart, name="add-to-cart"),
    path('shop/cart/', view_cart, name="view-cart"),
    path('shop/cart/plus/', cart_plus, name="cart-plus"),
    path('shop/cart/minus/', cart_minus, name="cart-minus"),
    path("shop/cart/empty/", empty_cart, name="empty-cart"),
    path("shop/checkout/", cart_checkout, name="checkout"),



] 
