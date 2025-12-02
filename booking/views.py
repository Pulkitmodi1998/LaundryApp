from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.messages import get_messages
from .forms import BookingForm


@login_required(login_url='accounts:login')
def booking_view(request):
    """
    Booking form:
    - Ensures only booking messages are shown.
    - Clears any leftover cart/service messages.
    """

    # ✅ STEP 1: Fully clear all old Django messages from session and memory
    storage = get_messages(request)
    list(storage)  # consume generator
    if hasattr(request, '_messages'):
        request._messages._queued_messages = []
    if '_messages' in request.session:
        del request.session['_messages']

    # ✅ STEP 2: Create form
    form = BookingForm(request.POST or None)

    # ✅ STEP 3: Handle POST submission
    if request.method == 'POST':
        if form.is_valid():
            form.save()

            # ✅ STEP 4: Clear again before showing new message
            storage = get_messages(request)
            list(storage)
            if hasattr(request, '_messages'):
                request._messages._queued_messages = []
            if '_messages' in request.session:
                del request.session['_messages']

            messages.success(request, "✅ Your booking has been submitted successfully!")
            return redirect('booking')
        else:
            # Form invalid → show only this message, no cart messages
            storage = get_messages(request)
            list(storage)
            if hasattr(request, '_messages'):
                request._messages._queued_messages = []
            if '_messages' in request.session:
                del request.session['_messages']

            messages.error(request, "⚠️ Please complete all required fields correctly.")

    # ✅ STEP 5: Clean render (no cart messages)
    return render(request, 'booking/booking.html', {'form': form})
