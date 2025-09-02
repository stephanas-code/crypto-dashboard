# models.py
#
# Complete data-model file that combines your custom ClientUser,
# deposit / withdrawal records, and full copy-trading schema.
#
# - Use `python manage.py makemigrations` then `migrate` after dropping
#   this into your Django project.
# - If you already had deposits/withdrawals in another app, either move
#   them here or split the file as you prefer; the relations work the
#   same either way.
# - The copy-trading section uses settings.AUTH_USER_MODEL so it will
#   work even if you later rename ClientUser or swap it for another
#   custom user model.

from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission
from django.utils.translation import gettext_lazy as _
from django.core.validators import RegexValidator, MinValueValidator, MaxValueValidator
from django_countries.fields import CountryField
from django.conf import settings
from django.utils import timezone
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey
from decimal import Decimal


# ───────────────────────────────────────────────
# General user-account choices
# ───────────────────────────────────────────────
ID_CHOICE = [
    ("International_Passport", "International Passport"),
    ("Driver_License", "Driver License"),
]

STATUS_CHOICE = [
    ("Verified", "Verified"),
    ("Not_Verified", "Not Verified"),
]

PACKAGE_CHOICE = [
    ("Micro : $50", "Micro"),
    ("Classic : $500", "Classic"),
    ("ECN : $500", "ECN"),
    ("ECN Pro: $5,000", "ECN Pro"),
    ("Prime : $50,000", "Prime"),
]


# ───────────────────────────────────────────────
# Custom user model
# ───────────────────────────────────────────────
class ClientUser(AbstractUser):
    traders = models.CharField(
        verbose_name=_("Full Name"),
        max_length=30,
        help_text=_("Shown as e.g. Wills Gary"),
    )
    deposit = models.DecimalField(
        verbose_name=_("Account Balance"),
        max_digits=10,
        decimal_places=2,
        default=0,
    )
    profit = models.DecimalField(
        verbose_name=_("Account Profit"),
        max_digits=10,
        decimal_places=2,
        default=0,
    )
    loss = models.DecimalField(
        verbose_name=_("Account Loss"),
        max_digits=10,
        decimal_places=2,
        default=0,
    )
    Bitcoin = models.DecimalField(
        verbose_name=_("Bitcoin Account"),
        max_digits=10,
        decimal_places=2,
        default=0,
    )
    Ethereum = models.DecimalField(
        verbose_name=_("Ethereum Account"),
        max_digits=10,
        decimal_places=2,
        default=0,
    )
    Binance = models.DecimalField(
        verbose_name=_("Binance BNB Account"),
        max_digits=10,
        decimal_places=2,
        default=0,
    )
    Other_asset = models.DecimalField(
        verbose_name=_("Other asset Account"),
        max_digits=10,
        decimal_places=2,
        default=0,
    )
    Rate_Of_Return = models.DecimalField(
        verbose_name=_("Rate Of Return"),
        max_digits=10,
        decimal_places=2,
        default=0,
    )
    date_of_birth = models.DateField(
        verbose_name=_("Date of birth"), blank=True, null=True
    )
    Address1 = models.CharField(
        verbose_name=_("Address line 1"), max_length=100, blank=True, null=True
    )
    Address2 = models.CharField(
        verbose_name=_("Address line 2"), max_length=100, blank=True, null=True
    )
    zip_code = models.CharField(
        verbose_name=_("Zip Code"), max_length=10, blank=True, null=True
    )
    city = models.CharField(
        verbose_name=_("City"), max_length=30, blank=True, null=True
    )
    country = CountryField(blank=True, null=True)

    phone_regex = RegexValidator(
        regex=r"^\+?[1-9]\d{1,16}$", message="Enter a valid international number"
    )
    mobile_number = models.CharField(
        validators=[phone_regex],
        verbose_name=_("Mobile Number"),
        blank=False,
        max_length=17,
    )

    photo = models.ImageField(
        verbose_name=_("Your Photo"),
        upload_to="photos/",
        default="photos/default.jpg",
    )
    identity = models.CharField(max_length=25, choices=ID_CHOICE)
    status = models.CharField(
        max_length=25, choices=STATUS_CHOICE, default="Not Verified"
    )
    package = models.CharField(
        max_length=25, choices=PACKAGE_CHOICE, default="Micro"
    )
    id_photo = models.ImageField(
        verbose_name=_("ID Photo"),
        upload_to="photos/",
        default="photos/defaultid.jpg",
    )

    # Avoid M2M clashes with built-in AbstractUser relations
    groups = models.ManyToManyField(
        Group,
        related_name="clientuser_groups",
        blank=True,
        help_text="The groups this user belongs to.",
        verbose_name="groups",
    )
    user_permissions = models.ManyToManyField(
        Permission,
        related_name="clientuser_permissions",
        blank=True,
        help_text="Specific permissions for this user.",
        verbose_name="user permissions",
    )

    # Copy-trading helper: traders this user follows
    follows_traders = models.ManyToManyField(
        "TraderProfile",          # string reference is fine (declared below)
        through="CopyRelationship",
        related_name="followed_by",
        blank=True,
    )

    def __str__(self):
        return self.username


# ───────────────────────────────────────────────
# Deposit records
# ───────────────────────────────────────────────
class Bitcoin(models.Model):
    name = models.CharField(_("Deposit's Name"), max_length=30, blank=True)
    proof = models.ImageField(_("Payment Photo"), upload_to="photos/", default="photos/default.jpg")
    message = models.CharField(_("Amount Deposited"), max_length=100, blank=True)


class Ethereum(models.Model):
    name = models.CharField(_("Deposit's Name"), max_length=30, blank=True)
    proof = models.ImageField(_("Payment Photo"), upload_to="photos/", default="photos/default.jpg")
    message = models.CharField(_("Amount Deposited"), max_length=100, blank=True)


class Solana(models.Model):
    name = models.CharField(_("Deposit's Name"), max_length=30, blank=True)
    proof = models.ImageField(_("Payment Photo"), upload_to="photos/", default="photos/default.jpg")
    message = models.CharField(_("Amount Deposited"), max_length=100, blank=True)


class Avalanche(models.Model):
    name = models.CharField(_("Deposit's Name"), max_length=30, blank=True)
    proof = models.ImageField(_("Payment Photo"), upload_to="photos/", default="photos/default.jpg")
    message = models.CharField(_("Amount Deposited"), max_length=100, blank=True)


class Polkadot(models.Model):  # DOT
    name = models.CharField(_("Deposit's Name"), max_length=30, blank=True)
    proof = models.ImageField(_("Payment Photo"), upload_to="photos/", default="photos/default.jpg")
    message = models.CharField(_("Amount Deposited"), max_length=100, blank=True)


class Litecoin(models.Model):
    name = models.CharField(_("Deposit's Name"), max_length=30, blank=True)
    proof = models.ImageField(_("Payment Photo"), upload_to="photos/", default="photos/default.jpg")
    message = models.CharField(_("Amount Deposited"), max_length=100, blank=True)


class Cardano(models.Model):
    name = models.CharField(_("Deposit's Name"), max_length=30, blank=True)
    proof = models.ImageField(_("Payment Photo"), upload_to="photos/", default="photos/default.jpg")
    message = models.CharField(_("Amount Deposited"), max_length=100, blank=True)


class Toncoin(models.Model):
    name = models.CharField(_("Deposit's Name"), max_length=30, blank=True)
    proof = models.ImageField(_("Payment Photo"), upload_to="photos/", default="photos/default.jpg")
    message = models.CharField(_("Amount Deposited"), max_length=100, blank=True)



class Bitcoin_Cash(models.Model):
    name = models.CharField(_("Deposit's Name"), max_length=30, blank=True)
    proof = models.ImageField(_("Payment Photo"), upload_to="photos/", default="photos/default.jpg")
    message = models.CharField(_("Amount Deposited"), max_length=100, blank=True)


class XRP_Wallet (models.Model):
    name = models.CharField(_("Deposit's Name"), max_length=30, blank=True)
    proof = models.ImageField(_("Payment Photo"), upload_to="photos/", default="photos/default.jpg")
    message = models.CharField(_("Amount Deposited"), max_length=100, blank=True)

class Bank_Deposit(models.Model):
    name = models.CharField(_("Deposit's Name"), max_length=30, blank=True)
    proof = models.ImageField(_("Payment Photo"), upload_to="photos/", default="photos/default.jpg")
    message = models.CharField(_("Amount Deposited"), max_length=100, blank=True)



from django.conf import settings  # points to the AUTH_USER_MODEL

class DepositHistory(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='deposits'  # this makes user.deposits work
    )
    deposit_type = models.CharField(max_length=50)
    depositor_name = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    proof_image = models.ImageField(upload_to='photos/', default='photos/default.jpg')
    status = models.CharField(max_length=20, choices=[('pending', 'Pending'), ('verified', 'Verified')], default='pending')
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    deposit_object = GenericForeignKey('content_type', 'object_id')
    admin_note = models.TextField(blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)




# ───────────────────────────────────────────────
# Withdrawal records
# ───────────────────────────────────────────────


class Withdrawal(models.Model):
    WITHDRAWAL_METHODS = (
        ('BANK', 'Bank Transfer'),
        ('BTC', 'Bitcoin'),
        ('BCH', 'Bitcoin Cash'),
        ('LTC', 'Litecoin'),
        ('ETH', 'Ethereum'),
        ('SOL', 'Solana'),
        ('AVAX', 'Avalanche'),
        ('DOT', 'Polkadot'),
        ('ADA', 'Cardano'),
        ('TON', 'Toncoin'),
    )

    method = models.CharField(_("Withdrawal Method"), max_length=10, choices=WITHDRAWAL_METHODS)
    bank_name = models.CharField(_("Bank Name"), max_length=30, blank=True)  # For bank withdrawals
    account_holder = models.CharField(_("Account Holder"), max_length=30, blank=True)
    account_number = models.CharField(_("Account Number"), max_length=100, blank=True)  # For bank withdrawals
    wallet_address = models.CharField(_("Wallet Address"), max_length=100, blank=True)  # For crypto withdrawals
    amount = models.DecimalField(_("Amount"), max_digits=10, decimal_places=2)  # Changed to DecimalField for currency
    created_at = models.DateTimeField(_("Created At"), auto_now_add=True)

    class Meta:
        verbose_name = _("Withdrawal")
        verbose_name_plural = _("Withdrawals")

    def __str__(self):
        return f"{self.account_holder} - {self.method} - ${self.amount}"


class CryptoAddress(models.Model):
    ethereum = models.CharField(_("Ethereum"), max_length=100, blank=True)
    bitcoin = models.CharField(_("Bitcoin"), max_length=100, blank=True)
    usdt = models.CharField(_("USDT"), max_length=100, blank=True)
    bitcoin_Cash = models.CharField(_("Bitcoin Cash"), max_length=100, blank=True)
    xrp_wallet = models.CharField("XRP Wallet", max_length=255, blank=True, null=True)
    solana = models.CharField(_("Solana"), max_length=100, blank=True)
    avalanche = models.CharField(_("Avalanche"), max_length=100, blank=True)
    polkadot = models.CharField(_("Polkadot (DOT)"), max_length=100, blank=True)
    litecoin = models.CharField(_("Litecoin"), max_length=100, blank=True)  # already in Withdrawal but added here too
    cardano = models.CharField(_("Cardano"), max_length=100, blank=True)
    toncoin = models.CharField(_("Toncoin"), max_length=100, blank=True)


# ═══════════════════════════════════════════════
# COPY-TRADING SCHEMA
# ═══════════════════════════════════════════════
class TraderProfile(models.Model):
    """
    One-to-one extension turning a ClientUser into a strategy provider.
    """
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="trader_profile",
    )
    display_name = models.CharField(max_length=60, blank=True)
    bio = models.TextField(blank=True)

    fee_percent = models.DecimalField(
        max_digits=5, decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(50)],
        help_text="Performance-fee share paid by followers (%)",
    )
    total_return_pct = models.DecimalField(max_digits=9, decimal_places=2, default=0)
    win_rate_pct = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    risk_score = models.PositiveSmallIntegerField(
        default=5, validators=[MinValueValidator(1), MaxValueValidator(10)]
    )
    followers_count = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Trader Profile"

    def __str__(self):
        return self.display_name or self.user.username


class CopyRelationship(models.Model):
    """
    Through-table connecting followers with traders (Many-to-Many).
    """
    follower = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="copy_relationships",
    )
    trader_profile = models.ForeignKey(
        TraderProfile,
        on_delete=models.CASCADE,
        related_name="copy_relationships",
    )

    allocation_usd = models.DecimalField(
        max_digits=20, decimal_places=2,
        help_text="Capital reserved for copying this trader",
    )
    copy_ratio = models.DecimalField(
        max_digits=6, decimal_places=4, default=1.0,
        validators=[MinValueValidator(0), MaxValueValidator(5)],
        help_text="Position-size multiplier (1 = same size as trader)",
    )

    is_active = models.BooleanField(default=True)
    started_at = models.DateTimeField(auto_now_add=True)
    last_copied_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ("follower", "trader_profile")
        verbose_name = "Copy Relationship"

    def __str__(self):
        return f"{self.follower} → {self.trader_profile.user}"


class TradeSignal(models.Model):
    """
    Original trade published by a trader; followers mirror it.
    """
    SIDE_CHOICES = [("BUY", "Buy"), ("SELL", "Sell")]
    STATUS_CHOICES = [("OPEN", "Open"), ("CLOSED", "Closed"), ("CANCELLED", "Cancelled")]

    trader_profile = models.ForeignKey(
        TraderProfile,
        on_delete=models.CASCADE,
        related_name="trade_signals",
    )
    symbol = models.CharField(max_length=20)  # e.g. BTC-USDT
    side = models.CharField(max_length=4, choices=SIDE_CHOICES)
    leverage = models.PositiveSmallIntegerField(default=1)
    quantity = models.DecimalField(max_digits=20, decimal_places=8)

    entry_price = models.DecimalField(max_digits=20, decimal_places=8)
    exit_price = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)

    opened_at = models.DateTimeField(default=timezone.now)
    closed_at = models.DateTimeField(null=True, blank=True)

    pnl_usd = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="OPEN")

    class Meta:
        indexes = [models.Index(fields=["symbol", "status"])]
        verbose_name = "Trader Signal"

    def __str__(self):
        return f"{self.symbol} {self.side} @{self.entry_price} ({self.trader_profile})"


class CopiedTrade(models.Model):
    """
    Mirrored execution of a TradeSignal for an individual follower.
    """
    copy_rel = models.ForeignKey(
        CopyRelationship,
        on_delete=models.CASCADE,
        related_name="copied_trades",
    )
    trade_signal = models.ForeignKey(
        TradeSignal,
        on_delete=models.CASCADE,
        related_name="copies",
    )

    quantity = models.DecimalField(max_digits=20, decimal_places=8)
    entry_price = models.DecimalField(max_digits=20, decimal_places=8)
    exit_price = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)

    opened_at = models.DateTimeField()
    closed_at = models.DateTimeField(null=True, blank=True)

    pnl_usd = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    fee_paid_usd = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)

    class Meta:
        indexes = [models.Index(fields=["copy_rel", "opened_at"])]
        verbose_name = "Copied Trade"

    def __str__(self):
        return f"{self.copy_rel.follower} copy of {self.trade_signal}"

# ═══════════════════════════════════════════════
# BOT TRADING
# ═══════════════════════════════════════════════



class botTrading(models.Model):
    name = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='bot_trade_account'  # this makes user.bot_trade_account work
    )
    amount = models.CharField(_("amount"), max_length=100, blank=True)
    




# -----------------------------
# Trade Models
# -----------------------------

class Trade(models.Model):
    SIDE_CHOICES = (
        ("BUY", "Buy"),
        ("SELL", "Sell"),
    )

    STATUS_OPEN = "OPEN"
    STATUS_CLOSED = "CLOSED"
    STATUS_CANCELLED = "CANCELLED"

    STATUS_CHOICES = (
        (STATUS_OPEN, "Open"),
        (STATUS_CLOSED, "Closed"),
        (STATUS_CANCELLED, "Cancelled"),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    instrument = models.CharField(max_length=64, help_text="e.g. Crash 1000 Index")
    side = models.CharField(max_length=4, choices=SIDE_CHOICES)
    volume = models.DecimalField(max_digits=12, decimal_places=4, default=Decimal("0.2"))

    order_id = models.CharField(max_length=128, blank=True, null=True, unique=True)

    open_price = models.DecimalField(max_digits=12, decimal_places=4, null=True, blank=True)
    open_time = models.DateTimeField(null=True, blank=True)

    close_price = models.DecimalField(max_digits=12, decimal_places=4, null=True, blank=True)
    close_time = models.DateTimeField(null=True, blank=True)

    profit = models.DecimalField(max_digits=14, decimal_places=4, null=True, blank=True)

    status = models.CharField(max_length=16, choices=STATUS_CHOICES, default=STATUS_OPEN)

    comment = models.CharField(max_length=240, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("-created_at",)
        verbose_name = "Place your Trade"

    def __str__(self):
        return f"{self.instrument} {self.side} {self.volume} ({self.status})"

    def close(self, price: Decimal, time=None):
        """Mark trade as closed and compute profit (simple calculation).
        Profit calculation here is generic: (close_price - open_price) * volume for BUY
        and inverted for SELL. Adjust to your platform's contract size / pip value.
        """
        if not time:
            time = timezone.now()
        self.close_price = Decimal(price)
        self.close_time = time
        if self.open_price is not None:
            if self.side == "BUY":
                self.profit = (Decimal(self.close_price) - Decimal(self.open_price)) * Decimal(self.volume)
            else:
                self.profit = (Decimal(self.open_price) - Decimal(self.close_price)) * Decimal(self.volume)
        self.status = self.STATUS_CLOSED
        self.save()
