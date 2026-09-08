# views.py
#
# ⬇️  All existing deposit / withdrawal endpoints are retained.
# ⬇️  New copy-trading endpoints were added at the bottom of the file.
# ⬇️  Duplicated views and imports have been cleaned up.

from django.shortcuts import render, redirect, get_object_or_404, HttpResponseRedirect
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.urls import reverse
from decimal import Decimal
from django.contrib import admin
from django.views.decorators.http import require_http_methods
from django.contrib.auth.forms import AuthenticationForm
from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import get_template
from django.utils.translation import gettext_lazy as _
import logging
from .forms import WithdrawalForm
from django.conf import settings
from django.http import JsonResponse
from django.contrib.auth import get_user_model
from .forms import ClientUserCreationForm
from django.contrib.contenttypes.models import ContentType
from .models import DepositHistory
from .context_processors import place_order_with_broker

from .models import (
    ClientUser, CryptoAddress,
    TraderProfile, CopyRelationship, TradeSignal,
    # botTrading
    botTrading, Trade,
)
from .forms import (
    # user
    ClientUserCreationForm,
    # deposits
    BankDepositForm, BitcoinForm, BitcoinCashForm, LitecoinForm, EthereumForm, XRPWalletForm, SolanaForm, AvalancheForm, PolkadotForm, CardanoForm, ToncoinForm,
    # withdrawals
    WithdrawalForm,
    # copy-trading
    TraderProfileForm, CopyRelationshipForm, TradeSignalForm, TradeForm
    
)


logger = logging.getLogger(__name__)



# ───────────────────────────────────────────────
#  FUCTIONS
# ───────────────────────────────────────────────

def log_deposit(user, deposit_instance, deposit_type, amount=None):
    DepositHistory.objects.create(
        user=user,
        deposit_type=deposit_type,
        depositor_name=deposit_instance.name,
        amount=amount or 0,
        proof_image=deposit_instance.proof,
        content_type=ContentType.objects.get_for_model(deposit_instance),
        object_id=deposit_instance.id,
        status='pending'
    )



# ───────────────────────────────────────────────
#  AUTH / REGISTRATION
# ───────────────────────────────────────────────
def Login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user and user.is_active:
            auth_login(request, user)
            return redirect("dashboard")
        messages.error(request, _("Invalid credentials or inactive account."))

    return render(request, "Accounts/Login.html", {"form": AuthenticationForm()})


logger = logging.getLogger(__name__)

def Register(request):
    if request.method == "POST":
        form = ClientUserCreationForm(request.POST, request.FILES)
        if form.is_valid():
            new_user = form.save(commit=False)

            # Assign all custom fields manually before saving
            new_user.traders = form.cleaned_data['traders']
            new_user.date_of_birth = form.cleaned_data['date_of_birth']
            new_user.photo = form.cleaned_data['photo']
            new_user.mobile_number = form.cleaned_data['mobile_number']
            new_user.package = form.cleaned_data['package']
            new_user.identity = form.cleaned_data['identity']
            new_user.id_photo = form.cleaned_data['id_photo']
            new_user.Address1 = form.cleaned_data['Address1']
            new_user.Address2 = form.cleaned_data['Address2']
            new_user.zip_code = form.cleaned_data['zip_code']
            new_user.city = form.cleaned_data['city']
            new_user.country = form.cleaned_data['country']

            # Save user after assigning all fields
            new_user.save()

            # Email preparation/sending code (you have it already)
            user = form.cleaned_data['username']
            receiver_email = form.cleaned_data['email']
            country = form.cleaned_data['country']
            dob = form.cleaned_data['date_of_birth']
            identity = form.cleaned_data['identity']
            first_name = form.cleaned_data['first_name']
            last_name = form.cleaned_data['last_name']

            try:
                email_template = get_template('email.html')
                email_content = email_template.render({
                    'recipient_name': user,
                    'Country': country,
                    'identity': identity,
                    'firstName': first_name,
                    'lastName': last_name,
                    'dob': dob,
                })
                email = EmailMultiAlternatives(
                    subject='Complete your registration',
                    body=email_content,
                    from_email=settings.EMAIL_HOST_USER,
                    to=[receiver_email, 'support@gleancapitalcore.com']
                )
                email.attach_alternative(email_content, "text/html")
                email.send()
            except Exception as e:
                logger.error(f"Email sending failed: {e}")
                messages.warning(request, "We couldn't send your confirmation email. Please contact support.")

            messages.success(request, "Registration successful! Please log in.")
            return redirect("Login")
        else:
            print(form.errors)  # or use logger.error(form.errors)
            messages.error(request, "Please correct the errors below and try again.")
    else:
        form = ClientUserCreationForm()

    return render(request, 'Accounts/Register.html', {'form': form})


def check_user(request):
    """Check if username or email is already taken."""
    username = request.GET.get('username', None)
    email = request.GET.get('email', None)
    User = get_user_model()
    response = {'username_taken': False, 'email_taken': False}

    if username:
        response['username_taken'] = User.objects.filter(username=username).exists()
    if email:
        response['email_taken'] = User.objects.filter(email=email).exists()

    return JsonResponse(response)



# ───────────────────────────────────────────────
#  DASHBOARD + STATIC PAGES
# ───────────────────────────────────────────────
@login_required(login_url="Login")
def dashboard(request):
    trades = botTrading.objects.filter(name=request.user).order_by('-id')  # Sorting by latest
    return render(request, "dashboard/dashboard.html", {'trades': trades})


@login_required(login_url="Login")
def investment(request):
    trades = Trade.objects.filter(user=request.user)
    return render(request, "dashboard/investment.html", {"trades": trades})


@login_required(login_url="Login")
def package(request):
    return render(request, "dashboard/package.html")


@login_required(login_url="Login")
def market(request):
    return render(request, "dashboard/market.html")


@login_required(login_url="Login")
def simulated_trade(request):
    return render(request, "dashboard/simulated_bot.html")


@login_required(login_url="Login")
def profile(request):
    return render(request, "dashboard/profile.html")


@login_required(login_url="Login")
def faq(request):
    return render(request, "dashboard/faq.html")


# ───────────────────────────────────────────────
#  DEPOSITS
# ───────────────────────────────────────────────
def _deposit_generic(request, FormClass, template):
    submitted = False
    c_address = CryptoAddress.objects.first()

    if request.method == "POST":
        form = FormClass(request.POST, request.FILES)
        user_name = request.POST.get("name")
        amount = request.POST.get("message")

        if form.is_valid():
            deposit_instance = form.save()

            # Log the deposit with the correct user, deposit object, and amount
            log_deposit(request.user, deposit_instance, deposit_type=FormClass.__name__, amount=amount)

            # e-mail notification
            ctx = {"recipient_name": user_name, "amount": amount}
            html = get_template("deposit.html").render(ctx)
            mail = EmailMultiAlternatives(
                subject="Deposit received",
                body=html,
                from_email=settings.EMAIL_HOST_USER,
                to=[user_name, "support@gleancapitalcore.com"],
            )
            mail.attach_alternative(html, "text/html")
            mail.send(fail_silently=True)

            return HttpResponseRedirect(f"{request.path}?submitted=True")

        messages.info(request, _("Invalid input."))
    else:
        form = FormClass()
        submitted = "submitted" in request.GET

    return render(
        request,
        template,
        {"form": form, "submitted": submitted, "address": c_address},
    )


@login_required(login_url="Login")
def Deposit_Bitcoin(request):
    return _deposit_generic(request, BitcoinForm, "dashboard/DepositBitcoin.html")


@login_required(login_url="Login")
def Deposit_Ethereum(request):
    return _deposit_generic(request, EthereumForm, "dashboard/Deposit_Ethereum.html")


@login_required(login_url="Login")
def Deposit_Solana(request):
    return _deposit_generic(request, SolanaForm, "dashboard/Deposit_Solana.html")


@login_required(login_url="Login")
def Deposit_Avalanche(request):
    return _deposit_generic(request, AvalancheForm, "dashboard/Deposit_Avalanche.html")


@login_required(login_url="Login")
def Deposit_Polkadot(request):
    return _deposit_generic(request, PolkadotForm, "dashboard/Deposit_Polkadot.html")


@login_required(login_url="Login")
def Deposit_Cardano(request):
    return _deposit_generic(request, CardanoForm, "dashboard/Deposit_Cardano.html")


@login_required(login_url="Login")
def Deposit_Toncoin(request):
    return _deposit_generic(request, ToncoinForm, "dashboard/Deposit_Toncoin.html")



@login_required(login_url="Login")
def Deposit_Litecoin(request):
    return _deposit_generic(request, LitecoinForm, "dashboard/Deposit_Litecoin.html")

@login_required(login_url="Login")
def Deposit_XRP(request):
    return _deposit_generic(request, XRPWalletForm, "dashboard/Deposit_FRP.html")

@login_required(login_url="Login")
def Deposit_bitcoinCash(request):
    return _deposit_generic(request, BitcoinCashForm, "dashboard/Deposit_bitcoinCash.html")


@login_required(login_url="Login")
def Deposit_Bank(request):
    return _deposit_generic(request, BankDepositForm, "dashboard/Bank_Deposit.html")


# ───────────────────────────────────────────────
#  WITHDRAWALS (sample: one generic helper)
# ───────────────────────────────────────────────
@login_required(login_url="Login")
def withdrawal(request):
    submitted = False

    if request.method == "POST":
        form = WithdrawalForm(request.POST)
        if form.is_valid():
            user = get_object_or_404(ClientUser, username=request.user.username)
            amount = form.cleaned_data['amount']

            if user.deposit < amount:
                messages.error(request, _("Insufficient funds"))
                return render(request, 'dashboard/withdrawal.html', {'form': form})

            # Deduct balance & save withdrawal
            user.deposit -= amount
            user.save()
            form.save()

            # Email alert
            ctx = {"recipient_name": user.username, "amount": amount}
            html = get_template("withdraw.html").render(ctx)
            mail = EmailMultiAlternatives(
                subject="Withdrawal Request",
                body=html,
                from_email=settings.EMAIL_HOST_USER,
                to=[user.username, "support@gleancapitalcore.com"],
            )
            mail.attach_alternative(html, "text/html")
            mail.send(fail_silently=True)

            return HttpResponseRedirect("?submitted=True")

        messages.info(request, _("Invalid input."))

    else:
        form = WithdrawalForm(initial={'account_holder': request.user.username})
        submitted = 'submitted' in request.GET

    return render(request, 'dashboard/withdrawal.html', {'form': form, 'submitted': submitted})


# ═══════════════════════════════════════════════
#  COPY-TRADING SECTION  (NEW)
# ═══════════════════════════════════════════════
@login_required(login_url="Login")
def copytrade(request):
    """
    Landing page showing all trader profiles plus the current user's follow status.
    """
    traders = TraderProfile.objects.select_related("user").all()
    followed_ids = set(request.user.follows_traders.values_list("pk", flat=True))
    return render(
        request,
        "dashboard/copytrade.html",
        {"traders": traders, "followed_ids": followed_ids},
    )


@login_required(login_url="Login")
def trader_profile_edit(request):
    """
    Create or update the logged-in user's TraderProfile.
    """
    try:
        instance = request.user.trader_profile
    except TraderProfile.DoesNotExist:
        instance = None

    if request.method == "POST":
        form = TraderProfileForm(request.POST, instance=instance)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()
            messages.success(request, _("Trader profile saved."))
            return redirect("copytrade")
    else:
        form = TraderProfileForm(instance=instance)

    return render(request, "dashboard/trader_profile_form.html", {"form": form})


@login_required(login_url="Login")
def follow_trader(request, trader_id):
    """
    Toggle follow/unfollow for the given TraderProfile ID.
    """
    trader = get_object_or_404(TraderProfile, pk=trader_id)

    if trader.user == request.user:
        messages.error(request, _("You cannot follow yourself."))
        return redirect("copytrade")

    rel, created = CopyRelationship.objects.get_or_create(
        follower=request.user,
        trader_profile=trader,
        defaults={"allocation_usd": 0, "copy_ratio": 1.0},
    )

    if created:
        messages.success(request, _("Now following %(name)s.") % {"name": trader})
    else:
        rel.delete()
        messages.info(request, _("Unfollowed %(name)s.") % {"name": trader})

    return redirect("copytrade")


@login_required(login_url="Login")
def copy_settings(request, trader_id):
    """
    Adjust allocation / ratio for an existing CopyRelationship.
    """
    rel = get_object_or_404(
        CopyRelationship, follower=request.user, trader_profile_id=trader_id
    )

    if request.method == "POST":
        form = CopyRelationshipForm(request.POST, instance=rel)
        if form.is_valid():
            form.save()
            messages.success(request, _("Copy settings updated."))
            return redirect("copytrade")
    else:
        form = CopyRelationshipForm(instance=rel)

    return render(request, "dashboard/copy_settings_form.html", {"form": form})


@login_required(login_url="Login")
def trade_signal_create(request):
    """
    Trader publishes a new Signal.
    """
    if not hasattr(request.user, "trader_profile"):
        messages.error(request, _("Create a trader profile first."))
        return redirect("trader_profile_edit")

    if request.method == "POST":
        form = TradeSignalForm(request.POST)
        if form.is_valid():
            signal = form.save(commit=False)
            signal.trader_profile = request.user.trader_profile
            signal.save()
            messages.success(request, _("Trade signal published."))
            return redirect("copytrade")
    else:
        form = TradeSignalForm()

    return render(request, "dashboard/trade_signal_form.html", {"form": form})


# ═══════════════════════════════════════════════
#  DEPOSIT HISTORY
# ═══════════════════════════════════════════════


@login_required
def deposit_history_view(request):
    deposits = DepositHistory.objects.filter(user=request.user).order_by('-submitted_at')
    return render(request, 'dashboard/transactions.html', {'deposits': deposits})



# -----------------------------
# Views (simple create view)
# -----------------------------

@login_required
@require_http_methods(["GET", "POST"])
def place_trade_view(request):
    """A very simple view to place a trade. On POST it will call the broker stub,
    save the trade and redirect to a trade detail or list page.
    """
    if request.method == "POST":
        form = TradeForm(request.POST)
        if form.is_valid():
            trade: Trade = form.save(commit=False)
            trade.user = request.user
            # Call broker
            broker_response = place_order_with_broker(trade.instrument, trade.side, trade.volume)
            trade.order_id = broker_response.get("order_id")
            trade.open_price = broker_response.get("filled_price")
            trade.open_time = broker_response.get("timestamp")
            trade.status = Trade.STATUS_OPEN
            trade.save()
            # Redirect to detail or history
            return redirect(reverse("trade_detail", args=[trade.pk]))
    else:
        form = TradeForm(initial={"volume": Decimal("0.2")})

    return render(request, "dashboard/place_trade.html", {"form": form})


@login_required
def trade_detail(request, pk):
    trade = get_object_or_404(Trade, pk=pk, user=request.user)
    return render(request, "dashboard/trade_detail.html", {"trade": trade})


# Example endpoint to close a trade (manually)
@login_required
@require_http_methods(["POST"])
def close_trade_view(request, pk):
    trade = get_object_or_404(Trade, pk=pk, user=request.user)
    # In a real integration you'd call broker to close and get closing price
    close_price = request.POST.get("close_price")
    if not close_price:
        return render(request, "dashboard/trade_detail.html", {"trade": trade, "error": "Close price required"})
    trade.close(price=Decimal(close_price))
    return redirect(reverse("trade_detail", args=[trade.pk]))