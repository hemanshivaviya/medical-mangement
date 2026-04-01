from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import View, TemplateView, ListView, DetailView
from django.db.models import Q
from urllib.parse import unquote
from my_admin.models import *
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from my_admin.forms import *
from .utils import *
from django.db import transaction

# Create your views here.


def homepage(request):

    context = {
        "categories" : Category.objects.all(),
        "products" : Medicine.objects.all()[:4]
    }


    return render(request, "main/homepage.html", context)



class ShopGrid(ListView):
    model = Medicine
    template_name = "main/shop-grid.html"
    paginate_by = 8

    def get_queryset(self):
        queryset = super().get_queryset().order_by("name")

        query = self.request.GET.get("query", "").strip()
        category = self.request.GET.get("category", "").strip()

        category = unquote(category)    

        if query:
            queryset = queryset.filter(
                Q(name__icontains=query) | 
                Q(description__icontains=query) | 
                Q(category__name__icontains=query)
            )
        
        if category:
            queryset = queryset.filter(category__name__icontains=category) 

        return queryset.distinct()
    

class ProductDetail(DetailView):
    model = Medicine
    template_name = "main/product-detail.html"



@login_required
def view_cart(request):

    items = Cart.objects.filter(user=request.user)

    subtotal, delivery_charge, total = get_checkout_total_cart(items=items)

    context = {
        "items": items, 
        "subtotal": subtotal, 
        "delivery_charge": delivery_charge, 
        "total": total
    }

    return render(request, 'main/cart.html', context=context)



@login_required
def add_to_cart(request):
    if request.method == "POST":
        pk = request.POST.get("product_id")
        product = get_object_or_404(Medicine, pk=pk)

        item, created = Cart.objects.get_or_create(user=request.user, medicine=product, defaults={"quantity": 1})

        if not created: 
            if item.quantity < 5:
                item.quantity += 1
                item.save()
                messages.success(request, "Item added to cart.")
            else:
                messages.error(request, "You can't add more than 5 of this item.")
        else:
            messages.success(request, "Item added to cart.")

        return redirect(reverse_lazy("product-detail", kwargs={"pk": pk}))

    return redirect("home")


@login_required
def empty_cart(request):
    Cart.objects.filter(user=request.user).delete()
    messages.success(request, "Your cart has been emptied.")
    return redirect("view-cart")

@login_required
def cart_plus(request):
    if not request.POST:
        return redirect("home")
    
    item_id = request.POST["item_id"]

    item = get_object_or_404(Cart, pk=item_id)

    if item.quantity < 5:
        item.quantity += 1
        item.save()

    return redirect('view-cart')

@login_required
def cart_minus(request):
    if not request.POST:
        return redirect("home")
    
    item_id = request.POST["item_id"]

    item = get_object_or_404(Cart, pk=item_id)

    if item.quantity == 1:
        item.delete()
    else:
        item.quantity -= 1
        item.save()

    return redirect('view-cart')


# PROFILE

@login_required
def profile_settings(request):
    profile, created = Profile.objects.get_or_create(user=request.user, defaults={"phone": ""})

    address = Address.objects.filter(user=request.user, is_primary=True).first()
    if not address:
        address = Address(user=request.user, is_primary=True)
    
    if request.method == "POST":
        profile_form = ProfileForm(request.POST, instance=profile)
        address_form = AddressForm(request.POST, instance=address)

        if profile_form.is_valid() and address_form.is_valid():
            profile_form.save()
            address_form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect("profile-settings")

    else:
        profile_form = ProfileForm(instance=profile)
        address_form = AddressForm(instance=address)

    return render(request, "main/profile_settings.html", {
        "profile_form": profile_form,
        "address_form": address_form
    })


# CHECKOUT
@login_required
def cart_checkout(request):
    profile, created = Profile.objects.get_or_create(user=request.user, defaults={"phone": ""})

    address = Address.objects.filter(user=request.user, is_primary=True).first()
    if not address:
        messages.warning(request, "You need to add an address before proceeding to checkout.")
        return redirect("profile-settings")

    items = Cart.objects.filter(user=request.user)
    if not items.exists():
        messages.warning(request, "Your cart is empty!")
        return redirect("view-cart")

    subtotal, delivery_charge, total = get_checkout_total_cart(items=items)

    if not AllowedPincode.objects.filter(pincode=address.pincode).exists():
        messages.error(request, "Sorry, we do not deliver to your pincode.")
        return redirect("view-cart")

    insufficient_stock_items = []
    for item in items:
        stock = Stock.objects.filter(medicine=item.medicine).first()

        if not stock or stock.quantity < item.quantity:
            insufficient_stock_items.append(item.medicine.name)

    if insufficient_stock_items:
        messages.error(
            request,
            f"Insufficient stock for: {', '.join(insufficient_stock_items)}. Please update your cart."
        )
        return redirect("view-cart")

    if request.method == "POST":

        # Create Order
        order = Order.objects.create(user=request.user, status="Pending")

        for item in items:
            stock = Stock.objects.get(medicine=item.medicine)

            stock.quantity -= item.quantity
            stock.save()

            OrderItem.objects.create(order=order, medicine=item.medicine, quantity=item.quantity)

        items.delete()

        # Create Payment
        Payment.objects.create(order=order, payment_method="COD", status="Pending", amount=total)

        messages.success(request, "Your order has been placed successfully!")
        return redirect("order-success")

    context = {
        "profile": profile,
        "address": address,
        "subtotal": subtotal,
        "delivery_charge": delivery_charge,
        "total": total,
        "cart_items": items
    }

    return render(request, "main/checkout.html", context)

# ORDERS

@login_required
def order_success(request):
    return render(request, "main/order-success.html")

@login_required
def view_orders(request):
    orders = Order.objects.filter(user=request.user).order_by("-created_at")

    context = {
        "orders": orders
    }
    return render(request, "main/orders.html", context)


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    context = {
        "order": order
    }
    return render(request, "main/order.html", context)


@login_required
def cancel_order(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)

    if order.status in ["Pending", "Confirmed"]:
        order_items = OrderItem.objects.filter(order=order)
        for item in order_items:
            stock = Stock.objects.get(medicine=item.medicine)
            stock.quantity += item.quantity  
            stock.save()

        order.status = "Cancelled"
        order.save()

        payment = Payment.objects.filter(order=order).first()
        if payment:
            payment.status = "Cancelled"
            payment.save()

        messages.success(request, f"Order #{order.id} has been cancelled successfully. Payment status updated to 'Cancelled'.")
    else:
        messages.error(request, "This order cannot be cancelled.")

    return redirect('view-orders')



@login_required
def upload_prescription(request):
    if request.method == "POST":
        form = PrescriptionForm(request.POST, request.FILES)
        if form.is_valid():
            prescription = form.save(commit=False)
            prescription.user = request.user
            prescription.save()
            messages.success(request, "Prescription uploaded successfully!")
            return redirect("upload-prescription")
    else:
        form = PrescriptionForm()

    return render(request, "main/prescription-upload.html", {"form": form})


@login_required
def view_prescriptions(request):
    prescriptions = Prescription.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "main/prescriptions-view.html", {"prescriptions": prescriptions})