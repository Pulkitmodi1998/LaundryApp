from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from services.models import Service
from .models import Cart, CartItem
from django.contrib import messages
import uuid
from django.utils import timezone

@login_required
def add_to_cart(request, service_id):
    service = get_object_or_404(Service, id=service_id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    quantity = int(request.POST.get('quantity', 1))

    item, created = CartItem.objects.get_or_create(cart=cart, service=service)
    if not created:
        item.quantity += quantity
    else:
        item.quantity = quantity
    item.save()

    messages.success(request, f"{service.title} added to your cart.")
    return redirect('cart:cart')


@login_required
def view_cart(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_items = cart.items.all()
    total_price = cart.total_price()
    request.session['cart_total'] = float(total_price)
    return render(request, 'cart/cart.html', {
        'cart_items': cart_items,
        'total_price': total_price
    })


@login_required
def update_quantity(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        item.quantity = quantity
        item.save()
        messages.success(request, "Quantity updated successfully.")
    return redirect('cart:cart')


@login_required
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    item.delete()
    messages.success(request, "Item removed from your cart.")
    return redirect('cart:cart')


# ----------------------------
# CHECKOUT PAGE
# ----------------------------
def checkout(request):
    """Displays total before payment."""
    total = 0.0
    if request.user.is_authenticated:
        try:
            cart = Cart.objects.get(user=request.user)
            total = cart.total_price()
            request.session['cart_total'] = total
        except Cart.DoesNotExist:
            total = 0.0
    return render(request, "cart/checkout.html", {"total": total})


# ----------------------------
# PAYMENT FORM PAGE
# ----------------------------
@login_required
def payment_form(request):
    # Fetch cart
    cart = Cart.objects.filter(user=request.user).first()
    total_amount = cart.total_price() if cart else 0.0

    # Check empty cart or zero total
    if total_amount == 0:
        messages.warning(request, "Your cart is empty. Please add some services before proceeding to payment.")
        return redirect("services")  # Ensure 'services' URL name exists

    # Handle POST (Payment submission)
    if request.method == "POST":
        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        payment_method = request.POST.get("payment_method")
        payment_id = "F" + str(uuid.uuid4())[:7].upper()
        payment_status = "Successful"
        payment_date = timezone.now()

        # Clear cart after payment
        if cart:
            cart.items.all().delete()

        # Save payment details in session
        request.session["payment_details"] = {
            "full_name": full_name,
            "payment_id": payment_id,
            "payment_status": payment_status,
            "payment_method": payment_method,
            "amount_paid": total_amount,
            "payment_date": payment_date.strftime("%Y-%m-%d %H:%M:%S"),
        }

        return redirect("cart:payment_success")

    return render(request, "cart/payment_form.html", {"total": total_amount})


# ----------------------------
# PAYMENT SUCCESS PAGE
# ----------------------------
@login_required
def payment_success(request):
    payment_info = request.session.get("payment_details")
    if not payment_info:
        messages.warning(request, "No payment information found.")
        return redirect("home")

    # Remove from session after showing once
    request.session.pop("payment_details", None)
    return render(request, "cart/payment_details.html", payment_info)
