from django.contrib.auth.models import User
from .models import CopyRelationship
from decimal import Decimal

def copy_trading_context(request):
    if request.user.is_authenticated:
        active_copy_relationships = CopyRelationship.objects.filter(
            follower=request.user, is_active=True
        ).select_related("trader_profile__user")
    else:
        active_copy_relationships = []
    return {
        "active_copy_relationships": active_copy_relationships
    }



def place_order_with_broker(instrument: str, side: str, volume: Decimal) -> dict:
    """
    Stub: integrate with your broker here.
    Should return a dict with at least: {"order_id": str, "filled_price": Decimal, "timestamp": datetime}

    Example response used for testing.
    """
    from uuid import uuid4
    from django.utils import timezone
    fake_price = Decimal("5240.95") if side == "BUY" else Decimal("5248.77")
    return {
        "order_id": str(uuid4()),
        "filled_price": fake_price,
        "timestamp": timezone.now(),
    }


