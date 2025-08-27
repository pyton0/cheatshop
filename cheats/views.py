from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Order
from .models import Cheat


def home_view(request):
    cheats = Cheat.objects.all()
    return render(request, 'cheats/home.html', {'cheats': cheats})


def cheat_detail_view(request, pk):
    cheat = get_object_or_404(Cheat, pk=pk)
    return render(request, 'cheats/detail.html', {'cheat': cheat})


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Успішна реєстрація! Тепер увійдіть.")
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'cheats/register.html', {'form': form})


@login_required
def profile_view(request):
    return render(request, 'cheats/profile.html', {'user': request.user})

def payment_view(request, pk):
    cheat = get_object_or_404(Cheat, pk=pk)
    card_number = '4441 1144 4754 6217'
    return render(request, 'cheats/payment.html',{
        'cheat': cheat,
        'card_numer': card_number
    })

@login_required
def create_order_view(request, pk):
    cheat = get_object_or_404(Cheat, pk=pk)
    order = Order.objects.create(user=request.user, cheat=cheat)
    return redirect('cheat_payment', pk=cheat.pk)

def my_orders_view(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'cheats/my_orders.html',{'orders': orders})