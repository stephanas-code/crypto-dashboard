from django.urls import path
from .views import (
    Login, Register, dashboard, investment, package, market, simulated_trade, profile, faq,
    Deposit_Bitcoin, Deposit_Ethereum, Deposit_Litecoin, Deposit_bitcoinCash, Deposit_Bank, Deposit_XRP, Deposit_Solana, Deposit_Avalanche, Deposit_Polkadot, Deposit_Cardano, Deposit_Toncoin,
    deposit_history_view,
    withdrawal,check_user,
    copytrade, trader_profile_edit, follow_trader, copy_settings, trade_signal_create,
    place_trade_view,close_trade_view,trade_detail,
)
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Auth / Registration
    path('Login/', Login, name='Login'),
    path('Register/', Register, name='Register'),
    path('check-user/', check_user, name='check_user'),
    

    # Dashboard + static pages
    path('dashboard/', dashboard, name='dashboard'),
    path('investment/', investment, name='investment'),
    path('package/', package, name='package'),
    path('market/', market, name='market'),
    path('simulated_trade/', simulated_trade, name='simulated_trade'),
    path('profile/', profile, name='profile'),
    path('faq/', faq, name='faq'),

    # Deposits
    path('deposit_history_view/', deposit_history_view, name='deposit_history_view'),
    path('DepositBitcoin/', Deposit_Bitcoin, name='DepositBitcoin'),
    path('Deposit_Ethereum/', Deposit_Ethereum, name='Deposit_Ethereum'),
    path('Deposit_Litecoin/', Deposit_Litecoin, name='Deposit_Litecoin'),
    path('Deposit_bitcoinCash/', Deposit_bitcoinCash, name='Deposit_bitcoinCash'),
     path('Deposit_XRP/', Deposit_XRP, name='Deposit_XRP'),

    # New Coins
   # New Coins
    path('Deposit_Solana/', Deposit_Solana, name='Deposit_Solana'),
    path('Deposit_Avalanche/', Deposit_Avalanche, name='Deposit_Avalanche'),
    path('Deposit_Polkadot/', Deposit_Polkadot, name='Deposit_Polkadot'),
    path('Deposit_Cardano/', Deposit_Cardano, name='Deposit_Cardano'),
    path('Deposit_Toncoin/', Deposit_Toncoin, name='Deposit_Toncoin'),

    path('Deposit_Bank/', Deposit_Bank, name='Deposit_Bank'),

    # Withdrawals
    path('withdrawal/', withdrawal, name='withdrawal'),

    # Copy-trading section
    path('copytrade/', copytrade, name='copytrade'),
    path('trader_profile_edit/', trader_profile_edit, name='trader_profile_edit'),
    path('follow_trader/<int:trader_id>/', follow_trader, name='follow_trader'),
    path('copy_settings/<int:trader_id>/', copy_settings, name='copy_settings'),
    path('trade_signal_create/', trade_signal_create, name='trade_signal_create'),
    


    # Trading
    path('place/', place_trade_view, name='place_trade'),
    path('<int:pk>/', trade_detail, name='trade_detail'),
    path('<int:pk>/close/', close_trade_view, name='close_trade'),
]
