# admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.translation import gettext_lazy as _
# At the top
from unfold.admin import StackedInline, TabularInline


from .models import (
    # user
    ClientUser,
    # deposits
    Bitcoin, Ethereum, Solana, Avalanche, Polkadot, Cardano, Toncoin, Bitcoin_Cash, Litecoin, Bank_Deposit, XRP_Wallet,
    # withdrawals
    Withdrawal,
    # Deposit History
    DepositHistory,
    # misc
    CryptoAddress,
    # copy-trading
    TraderProfile, CopyRelationship, TradeSignal, CopiedTrade,
    # botTrading
    botTrading, Trade,
)


# ───────────────────────────────────────────────
#  Custom inlines
# ───────────────────────────────────────────────
class TraderProfileInline(StackedInline):  # ✅ Unfold's version
    model = TraderProfile
    fk_name = "user"
    can_delete = False
    extra = 0
    verbose_name_plural = "Trader Profile"
    ordering = ['-created_at']  # or use any sortable field in TraderProfile


class CopyRelationshipInline(TabularInline):  # ✅ Unfold's version
    model = CopyRelationship
    fk_name = "trader_profile"
    fields = ("follower", "allocation_usd", "copy_ratio", "is_active", "started_at")
    readonly_fields = ("started_at",)
    extra = 0
    ordering = ['-started_at']


class CopiedTradeInline(TabularInline):  # ✅ Unfold's version
    model = CopiedTrade
    fk_name = "trade_signal"
    extra = 0
    fields = (
        "copy_rel",
        "quantity",
        "entry_price",
        "exit_price",
        "pnl_usd",
        "fee_paid_usd",
        "opened_at",
        "closed_at",
    )
    readonly_fields = ("opened_at", "closed_at")
    ordering = ['-opened_at']


# ───────────────────────────────────────────────
#  ClientUser admin
# ───────────────────────────────────────────────
@admin.register(ClientUser)
class ClientUserAdmin(BaseUserAdmin):
    """Extends Django’s built-in UserAdmin with extra fields/inlines."""
    inlines = [TraderProfileInline]

    # what columns show in the list view
    list_display = (
        "username",
        "traders",
        "deposit",
        "profit",
        "loss",
        "status",
        "package",
        "is_staff",
    )
    list_filter = ("status", "package", "country", "is_staff", "is_superuser")
    search_fields = ("username", "email", "traders", "mobile_number")

    # add extra profile fields to the default fieldsets
    fieldsets = (
            (None, {
                "fields": ("username", "password")
            }),
            (_("Personal info"), {
                "fields": (
                    "first_name", "last_name", "email", "traders", "mobile_number", "date_of_birth",
                    "Address1", "Address2", "zip_code", "city", "country", "photo",
                    "identity", "id_photo"
                )
            }),
            (_("Account Status"), {
                "fields": ("status", "package", "deposit", "profit", "loss", "Bitcoin", "Ethereum","Binance", "Other_asset", "Rate_Of_Return",)
            }),
            (_("Permissions"), {
                "fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")
            }),
            (_("Important dates"), {
                "fields": ("last_login", "date_joined")
            }),
        )

    add_fieldsets = (
    (None, {
        "classes": ("wide",),
        "fields": ("username", "password1", "password2", "traders", "email", "mobile_number"),
    }),
)


# ───────────────────────────────────────────────
#  Copy-trading admin
# ───────────────────────────────────────────────
@admin.register(TraderProfile)
class TraderProfileAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "display_name",
        "fee_percent",
        "total_return_pct",
        "win_rate_pct",
        "risk_score",
        "followers_count",
    )
    search_fields = ("user__username", "display_name")
    list_filter = ("risk_score",)
    inlines = [CopyRelationshipInline]


@admin.register(CopyRelationship)
class CopyRelationshipAdmin(admin.ModelAdmin):
    list_display = (
        "follower",
        "trader_profile",
        "allocation_usd",
        "copy_ratio",
        "is_active",
        "started_at",
        "last_copied_at",
    )
    list_filter = ("is_active",)
    search_fields = (
        "follower__username",
        "trader_profile__user__username",
    )
    autocomplete_fields = ("follower", "trader_profile")


@admin.register(TradeSignal)
class TradeSignalAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "trader_profile",
        "symbol",
        "side",
        "quantity",
        "leverage",
        "entry_price",
        "exit_price",
        "status",
        "opened_at",
        "closed_at",
        "pnl_usd",
    )
    list_filter = ("side", "status", "symbol")
    search_fields = ("trader_profile__user__username", "symbol")
    date_hierarchy = "opened_at"
    inlines = [CopiedTradeInline]
    autocomplete_fields = ("trader_profile",)


@admin.register(CopiedTrade)
class CopiedTradeAdmin(admin.ModelAdmin):
    list_display = (
        "trade_signal",
        "copy_rel",
        "quantity",
        "entry_price",
        "exit_price",
        "pnl_usd",
        "fee_paid_usd",
        "opened_at",
        "closed_at",
    )
    list_filter = ("opened_at", "closed_at")
    search_fields = (
        "copy_rel__follower__username",
        "copy_rel__trader_profile__user__username",
        "trade_signal__symbol",
    )
    autocomplete_fields = ("copy_rel", "trade_signal")


@admin.register(DepositHistory)
class DepositHistoryAdmin(admin.ModelAdmin):
    list_display = ('depositor_name', 'deposit_type', 'status', 'submitted_at')
    list_filter = ('status', 'deposit_type')
    search_fields = ('depositor_name', 'amount')

# ───────────────────────────────────────────────
#  Simple deposit / withdrawal admin helpers
# ───────────────────────────────────────────────
class SimpleNameAdmin(admin.ModelAdmin):
    list_display = ("name", "message")
    search_fields = ("name", "message")


class SimpleWithdrawAdmin(admin.ModelAdmin):
    list_display = ("name", "amount")
    search_fields = ("name",)


# -----------------------------
# Admin registration
# -----------------------------

@admin.register(Trade)
class TradeAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "instrument", "side", "volume", "open_price", "close_price", "profit", "status", "created_at")
    list_filter = ("status", "instrument", "side")
    search_fields = ("order_id", "instrument", "user__username")



    

admin.site.register(Bitcoin, SimpleNameAdmin)
admin.site.register(Ethereum, SimpleNameAdmin)
admin.site.register(Bitcoin_Cash, SimpleNameAdmin)
admin.site.register(Litecoin, SimpleNameAdmin)
admin.site.register(Bank_Deposit, SimpleNameAdmin)
admin.site.register(XRP_Wallet, SimpleNameAdmin)

# New coins
admin.site.register(Solana, SimpleNameAdmin)
admin.site.register(Avalanche, SimpleNameAdmin)
admin.site.register(Polkadot, SimpleNameAdmin)
admin.site.register(Cardano, SimpleNameAdmin)
admin.site.register(Toncoin, SimpleNameAdmin)

admin.site.register(Withdrawal)

admin.site.register(CryptoAddress)

admin.site.register(botTrading, SimpleWithdrawAdmin)
