from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission
from django.utils.translation import gettext_lazy as _
from django.core.validators import RegexValidator
from django_countries.fields import CountryField


# Create your models here.

class ContactUs(models.Model):
    firstName = models.CharField(verbose_name=_("First Name"), max_length=30, blank=True)
    lastName = models.CharField(verbose_name=_("Last Name"), max_length=30, blank=True )
    country = CountryField(blank=True, null=True )
    email = models.EmailField(max_length=245)
    phone_regex = RegexValidator(regex=r'^\+?[1-9]\d{1,16}$', message="Enter a valid  international number")
    mobileNumber = models.CharField(validators=[phone_regex], verbose_name=_("Mobile Number"), blank=False, max_length=17)
   
