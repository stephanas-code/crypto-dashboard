# forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django_countries import countries
from django_countries.widgets import CountrySelectWidget
from django.core.exceptions import ValidationError
from django.utils import timezone
from django.core.validators import RegexValidator
from .models import PACKAGE_CHOICE,ID_CHOICE
import re
from .models import (
    # users
    ClientUser,
    # deposits
    Bank_Deposit, Bitcoin, Bitcoin_Cash, Litecoin, Ethereum, XRP_Wallet, Solana, Avalanche, Polkadot, Cardano, Toncoin,
    # withdrawals
    Withdrawal,
    # copy-trading
    TraderProfile, CopyRelationship, TradeSignal,
    # trade
    Trade,
)

# ───────────────────────────────────────────────
#  USER FORMS
# ───────────────────────────────────────────────


class ClientUserCreationForm(UserCreationForm):
    """
    Enhanced sign-up form for front-facing registration.
    Supports all fields in the registration template, with custom validation
    and user-friendly features for a trading platform.
    """
    traders = forms.CharField(
        max_length=30,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Mr. Alex Rooney",
            "required": "required",                  # HTML5
            "onchange": "GLOBAL.getState(this,1)",
            "title": "Your full name for trading purposes."
        }),
        help_text="Enter your full name (e.g., Wills Gary) for your trading account.",
        required=True,
    )
    date_of_birth = forms.DateField(
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date',
            'max': timezone.now().strftime('%Y-%m-%d'),
            'required': 'true',
            'title': 'Select your date of birth.'
        }),
        help_text="You must be at least 18 years old to register.",
        required=True
    )
    photo = forms.ImageField(
        widget=forms.FileInput(attrs={
            'class': 'form-control',
            'accept': 'image/*',
            'isrequired': 'true',
            'required': 'true',
            'title': 'Upload a recent profile photo.'
        }),
        help_text="Upload a recent photo for your account profile (JPEG/PNG).",
        required=True
    )
    mobile_number = forms.CharField(
        max_length=17,
        validators=[
            RegexValidator(
                regex=r'^\+?[1-9]\d{1,16}$',
                message="Enter a valid international number (e.g., +1234567890)."
            )
        ],
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '+1234567890',
            'isrequired': 'true',
            'validationtype': 'text',
            'maxlength': '17',
            'required': 'true',
            'title': 'Enter your phone number with country code.'
        }),
        help_text="Include country code (e.g., +1 for USA)."
    )
    package = forms.ChoiceField(
        choices=PACKAGE_CHOICE,
        widget=forms.Select(attrs={
            'class': 'form-control',
            'isrequired': 'true',
            'required': 'true',
            'onchange': 'GLOBAL.getState(this,1)',
            'title': 'Select your trading plan.'
        }),
        help_text="Choose your preferred trading plan (e.g., Micro, Pro)."
    )
    identity = forms.ChoiceField(
        choices=ID_CHOICE,
        widget=forms.Select(attrs={
            'class': 'form-control',
            'isrequired': 'true',
            'required': 'true',
            'onchange': 'GLOBAL.getState(this,1)',
            'title': 'Select the type of identification document.'
        }),
        help_text="Select the type of ID you’re uploading."
    )
    id_photo = forms.ImageField(
        widget=forms.FileInput(attrs={
            'class': 'form-control',
            'accept': 'image/*',
            'isrequired': 'true',
            'required': 'true',
            'title': 'Upload a clear image of your ID.'
        }),
        help_text="Upload a clear image of your ID (JPEG/PNG).",
        required=True
    )
    Address1 = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your street address',
            'isrequired': 'true',
            'validationtype': 'text',
            'required': 'true',
            'title': 'Your primary street address.'
        }),
        help_text="Your primary street address.",
        required=True
    )
    Address2 = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Apartment, suite, etc. (optional)',
            'isrequired': 'false',
            'validationtype': 'text',
            'title': 'Optional secondary address details.'
        }),
        help_text="Optional: Apartment, suite, etc."
    )
    zip_code = forms.CharField(
        max_length=10,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your zip code',
            'isrequired': 'true',
            'validationtype': 'text',
            'maxlength': '10',
            'required': 'true',
            'title': 'Your postal or zip code.'
        }),
        help_text="Your postal or zip code.",
        required=True
    )
    city = forms.CharField(
        max_length=30,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your city',
            'isrequired': 'true',
            'validationtype': 'text',
            'required': 'true',
            'title': 'Your city of residence.'
        }),
        help_text="Your city of residence.",
        required=True
    )
    country = forms.ChoiceField(
        choices=countries,
        widget=CountrySelectWidget(attrs={
            'class': 'form-control',
            'isrequired': 'true',
            'required': 'true',
            'onchange': 'GLOBAL.getState(this,1)',
            'title': 'Select your country of residence.'
        }),
        help_text="Select your country of residence.",
        required=True
    )
    Currency = forms.ChoiceField(
        choices=[('USD', 'USD')],
        widget=forms.Select(attrs={
            'class': 'form-control',
            'id': 'id_Currency',
            'title': 'Select your preferred currency.'
        }),
        help_text="Currently supports USD only.",
        required=False
    )
    groups = forms.ChoiceField(
        choices=[
            ('trader', 'Trader'),
            ('investor', 'Investor')
        ],
        widget=forms.Select(attrs={
            'class': 'form-control',
            'isrequired': 'true',
            'required': 'true',
            'title': 'Select your account type.'
        }),
        help_text="Choose your account type (e.g., Trader, Investor).",
        required=True
    )

    class Meta:
        model = ClientUser
        fields = [
            'username', 'first_name', 'last_name', 'email', 'password1', 'password2',
            'traders', 'date_of_birth', 'photo', 'mobile_number', 'package', 'identity',
            'id_photo', 'Address1', 'Address2', 'zip_code', 'city', 'country'
        ]
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Use your email',
                'isrequired': 'true',
                'validationtype': 'text',
                'type': 'email',
                'required': 'true',
                'title': 'Your username must be a valid email address.'
            }),
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your first name',
                'isrequired': 'true',
                'validationtype': 'text',
                'required': 'true',
                'title': 'Your legal first name.'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your last name',
                'isrequired': 'true',
                'validationtype': 'text',
                'required': 'true',
                'title': 'Your legal last name.'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Use the same email for username',
                'isrequired': 'true',
                'validationtype': 'email',
                'required': 'true',
                'title': 'This email will be used for notifications.'
            }),
            'password1': forms.PasswordInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your password',
                'isrequired': 'true',
                'validationtype': 'text',
                'autocomplete': 'new-password',
                'required': 'true',
                'title': 'Create a secure password.'
            }),
            'password2': forms.PasswordInput(attrs={
                'class': 'form-control',
                'placeholder': 'Confirm your password',
                'isrequired': 'true',
                'validationtype': 'text',
                'autocomplete': 'new-password',
                'required': 'true',
                'title': 'Re-enter your password to confirm.'
            }),
        }

    def clean_email(self):
        """Ensure email matches username and is unique."""
        email = self.cleaned_data.get('email')
        username = self.cleaned_data.get('username')
        if email != username:
            raise ValidationError("Email must match the username.")
        if ClientUser.objects.filter(email=email).exclude(username=username).exists():
            raise ValidationError("This email is already registered.")
        return email

    def clean_date_of_birth(self):
        """Ensure user is at least 18 years old."""
        dob = self.cleaned_data.get('date_of_birth')
        if dob:
            today = timezone.now().date()
            age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
            if age < 18:
                raise ValidationError("You must be at least 18 years old to register.")
        return dob

    def clean_mobile_number(self):
        """Validate phone number format (aligned with model validator)."""
        mobile_number = self.cleaned_data.get('mobile_number')
        if not re.match(r'^\+?[1-9]\d{1,16}$', mobile_number):
            raise ValidationError("Enter a valid international number (e.g., +1234567890).")
        return mobile_number

    def clean_password1(self):
        """Enforce password requirements from HTML."""
        password1 = self.cleaned_data.get('password1')
        if len(password1) < 8:
            raise ValidationError("Password must be at least 8 characters long.")
        if not re.search(r'[@_$]', password1):
            raise ValidationError("Password must contain at least one special character (@, _, $).")
        if not re.search(r'[A-Z]', password1) or not re.search(r'[a-z]', password1):
            raise ValidationError("Password must contain at least one uppercase and one lowercase letter.")
        return password1

    def clean(self):
        """Ensure password1 and password2 match."""
        cleaned_data = super().clean()
        password1 = cleaned_data.get('password1')
        password2 = cleaned_data.get('password2')
        if password1 and password2 and password1 != password2:
            raise ValidationError("Passwords do not match.")
        return cleaned_data

class ClientUserUpdateForm(UserChangeForm):
    """
    Enhanced form for editing user profiles, excluding sensitive fields.
    Supports all fields from ClientUserCreationForm except passwords.
    """
    password = None  # Hide raw password hash
    traders = forms.CharField(
        max_length=30,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        required=True
    )
    date_of_birth = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        required=True
    )
    photo = forms.ImageField(
        widget=forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
        required=True
    )
    mobile_number = forms.CharField(
        max_length=17,
        validators=[
            RegexValidator(
                regex=r'^\+?[1-9]\d{1,16}$',
                message="Enter a valid international number (e.g., +1234567890)."
            )
        ],
        widget=forms.TextInput(attrs={'class': 'form-control'}),
    )
    package = forms.ChoiceField(
        choices=PACKAGE_CHOICE,
        widget=forms.Select(attrs={'class': 'form-control'}),
    )
    identity = forms.ChoiceField(
        choices=ID_CHOICE,
        widget=forms.Select(attrs={'class': 'form-control'}),
    )
    id_photo = forms.ImageField(
        widget=forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
        required=True
    )
    Address1 = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        required=True
    )
    Address2 = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
    )
    zip_code = forms.CharField(
        max_length=10,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        required=True
    )
    city = forms.CharField(
        max_length=30,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        required=True
    )
    country = forms.CharField(
        widget=CountrySelectWidget(attrs={'class': 'form-control'}),
        required=True
    )

    class Meta:
        model = ClientUser
        fields = [
            'username', 'first_name', 'last_name', 'email', 'traders', 'date_of_birth',
            'photo', 'mobile_number', 'package', 'identity', 'id_photo', 'Address1',
            'Address2', 'zip_code', 'city', 'country'
        ]
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'readonly': 'readonly'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }

    def clean_email(self):
        """Ensure email is unique except for the current user."""
        email = self.cleaned_data.get('email')
        if ClientUser.objects.filter(email=email).exclude(username=self.instance.username).exists():
            raise ValidationError("This email is already registered.")
        return email

    def clean_date_of_birth(self):
        """Ensure user is at least 18 years old."""
        dob = self.cleaned_data.get('date_of_birth')
        if dob:
            today = timezone.now().date()
            age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
            if age < 18:
                raise ValidationError("You must be at least 18 years old.")
        return dob

    def clean_mobile_number(self):
        """Validate phone number format."""
        mobile_number = self.cleaned_data.get('mobile_number')
        if not re.match(r'^\+?[1-9]\d{1,16}$', mobile_number):
            raise ValidationError("Enter a valid international number (e.g., +1234567890).")
        return mobile_number

# ───────────────────────────────────────────────
#  COPY-TRADING FORMS
# ───────────────────────────────────────────────
class TraderProfileForm(forms.ModelForm):
    """
    Lets an existing ClientUser create or edit their public trader profile.
    """
    class Meta:
        model  = TraderProfile
        fields = ["display_name", "bio", "fee_percent", "risk_score"]


class CopyRelationshipForm(forms.ModelForm):
    """
    Followers choose a trader, allocation, and size multiplier.
    `follower` is filled in the view (request.user) – we don’t expose it here.
    """
    class Meta:
        model  = CopyRelationship
        fields = ["trader_profile", "allocation_usd", "copy_ratio", "is_active"]


class TradeSignalForm(forms.ModelForm):
    """
    Trader publishes a new trade idea.
    """
    class Meta:
        model  = TradeSignal
        fields = ["symbol", "side", "leverage", "quantity", "entry_price"]


# ───────────────────────────────────────────────
#  DEPOSIT FORMS
# ───────────────────────────────────────────────
class BitcoinForm(forms.ModelForm):
    class Meta:
        model  = Bitcoin
        fields = ["name", "proof", "message"]


class BitcoinCashForm(forms.ModelForm):
    class Meta:
        model  = Bitcoin_Cash
        fields = ["name", "proof", "message"]


class EthereumForm(forms.ModelForm):
    class Meta:
        model  = Ethereum
        fields = ["name", "proof", "message"]


class LitecoinForm(forms.ModelForm):
    class Meta:
        model  = Litecoin
        fields = ["name", "proof", "message"]


class XRPWalletForm(forms.ModelForm):
    class Meta:
        model  = XRP_Wallet
        fields = ["name", "proof", "message"]


# New coin forms
class SolanaForm(forms.ModelForm):
    class Meta:
        model  = Solana
        fields = ["name", "proof", "message"]


class AvalancheForm(forms.ModelForm):
    class Meta:
        model  = Avalanche
        fields = ["name", "proof", "message"]


class PolkadotForm(forms.ModelForm):
    class Meta:
        model  = Polkadot
        fields = ["name", "proof", "message"]


class CardanoForm(forms.ModelForm):
    class Meta:
        model  = Cardano
        fields = ["name", "proof", "message"]


class ToncoinForm(forms.ModelForm):
    class Meta:
        model  = Toncoin
        fields = ["name", "proof", "message"]



class BankDepositForm(forms.ModelForm):
    class Meta:
        model  = Bank_Deposit
        fields = ["name", "proof", "message"]



# ───────────────────────────────────────────────
#  WITHDRAWAL FORMS
# ───────────────────────────────────────────────



class WithdrawalForm(forms.ModelForm):
    class Meta:
        model = Withdrawal
        fields = ['method', 'bank_name', 'account_holder', 'account_number', 'wallet_address', 'amount']
        widgets = {
            'method': forms.Select(attrs={'class': 'form-control', 'id': 'id_method'}),
            'bank_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Bank Name'}),
            'account_holder': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Account Holder Name'}),
            'account_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Account Number'}),
            'wallet_address': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Wallet Address'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Amount in USD', 'min': '0.01', 'step': '0.01'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        method = cleaned_data.get('method')
        bank_name = cleaned_data.get('bank_name')
        account_number = cleaned_data.get('account_number')
        wallet_address = cleaned_data.get('wallet_address')
        amount = cleaned_data.get('amount')

        # Validation based on withdrawal method
        if method == 'BANK':
            if not bank_name or not account_number:
                raise forms.ValidationError("Bank Name and Account Number are required for bank withdrawals.")
        elif method in ['BTC', 'BCH', 'LTC', 'ETH']:
            if not wallet_address:
                raise forms.ValidationError("Wallet Address is required for cryptocurrency withdrawals.")

        if amount and amount <= 0:
            raise forms.ValidationError("Amount must be greater than zero.")

        return cleaned_data
    


# ───────────────────────────────────────────────
#  TradeForm FORMS
# ───────────────────────────────────────────────

class TradeForm(forms.ModelForm):
    class Meta:
        model = Trade
        fields = ("instrument", "side", "volume", "comment")

    def clean_volume(self):
        vol = self.cleaned_data["volume"]
        if vol <= 0:
            raise forms.ValidationError("Volume must be positive")
        return vol

    def clean_instrument(self):
        instrument = self.cleaned_data["instrument"].strip()
        if not instrument:
            raise forms.ValidationError("Instrument is required")
        return instrument