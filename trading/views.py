from django.shortcuts import render, HttpResponseRedirect
from .forms import  ContactForm
from django.contrib import messages 
# Create your views here.




    
    


#TradingEnglish


def Index(request):
    return render(request, 'TradingEnglish/Index.html')
    

def Accounts(request):
    return render(request, 'TradingEnglish/Accounts.html')

def Education(request):
    return render(request, 'TradingEnglish/Education.html')

def Licenses(request):
    return render(request, 'TradingEnglish/Licenses.html',)

def Partners(request):
    return render(request, 'TradingEnglish/Partners.html',)

def Start(request):
    return render(request, 'TradingEnglish/Start.html')

def Trading(request):
    return render(request, 'TradingEnglish/Trading.html')

def About(request):
    return render(request, 'TradingEnglish/About.html')

def ClassicAccount(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/ClassicAccount.html', {
        'form' : form,
        'submitted' : submitted
        })

def ClassicPro(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/ClassicPro.html', {
        'form' : form,
        'submitted' : submitted
        })

def CompanyProfile(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/CompanyProfile.html', {
        'form' : form,
        'submitted' : submitted
        })

def ContactUs(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/ContactUs.html', {
        'form' : form,
        'submitted' : submitted
        })

def CreditBonus(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/CreditBonus.html', {
        'form' : form,
        'submitted' : submitted
        })

def Cryptocurrency(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/Cryptocurrency.html', {
        'form' : form,
        'submitted' : submitted
        })

def Deposit_Option(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/Deposit_Option.html', {
        'form' : form,
        'submitted' : submitted
        })

def ECNAccount(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/ECNAccount.html', {
        'form' : form,
        'submitted' : submitted
        })

def ECNPro(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/ECNPro.html', {
        'form' : form,
        'submitted' : submitted
        })

def EconomicCalendar(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/EconomicCalendar.html', {
        'form' : form,
        'submitted' : submitted
        })

def Forex_Calculator(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/Forex_Calculator.html', {
        'form' : form,
        'submitted' : submitted
        })

def forex(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/forex.html', {
    'form' : form,
    'submitted' : submitted
    })

def Fx_Bonuses_and_Promotions(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/Fx_Bonuses_and_Promotions.html', {
    'form' : form,
    'submitted' : submitted
    })

def Index_2(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/Index_2.html', {
    'form' : form,
    'submitted' : submitted
    })

def Indices(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/Indices.html', {
    'form' : form,
    'submitted' : submitted
    })

def IntroducingBroker(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/IntroducingBroker.html', {
    'form' : form,
    'submitted' : submitted
    })

def LegalDocument(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/LegalDocument.html', {
    'form' : form,
    'submitted' : submitted
    })

def MetalsEnergies(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/MetalsEnergies.html', {
    'form' : form,
    'submitted' : submitted
    })

def MicroAccount(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/MicroAccount.html', {
    'form' : form,
    'submitted' : submitted
    })

def MT4Android(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/MT4Android.html', {
    'form' : form,
    'submitted' : submitted
    })

def MT4Desktop(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/MT4Desktop.html', {
    'form' : form,
    'submitted' : submitted
    })

def MT4IPhone(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/MT4IPhone.html', {
    'form' : form,
    'submitted' : submitted
    })

def OurMission(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/OurMission.html', {
    'form' : form,
    'submitted' : submitted
    })

def PartnerAdvantages(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/PartnerAdvantages.html', {
    'form' : form,
    'submitted' : submitted
    })

def PartnerContact(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/PartnerContact.html', {
    'form' : form,
    'submitted' : submitted
    })

def PartnerMarketingTools(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/PartnerMarketingTools.html', {
    'form' : form,
    'submitted' : submitted
    })

def PartnerType(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/PartnerType.html', {
    'form' : form,
    'submitted' : submitted
    })

def Prime(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/Prime.html', {
    'form' : form,
    'submitted' : submitted
    })

def PrimeAccount(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/PrimeAccount.html', {
    'form' : form,
    'submitted' : submitted
    })

def ProgramsRegional(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/ProgramsRegional.html', {
    'form' : form,
    'submitted' : submitted
    })

def ProgramsWhitelabel(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/ProgramsWhitelabel.html', {
    'form' : form,
    'submitted' : submitted
    })

def RetailAccount(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/RetailAccount.html', {
    'form' : form,
    'submitted' : submitted
    })

def SecurityFunds(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/SecurityFunds.html', {
    'form' : form,
    'submitted' : submitted
    })

def Shares(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/Shares.html', {
    'form' : form,
    'submitted' : submitted
    })

def Start_Copying(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/Start_Copying.html', {
    'form' : form,
    'submitted' : submitted
    })

def TopFundManager(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/TopFundManager.html', {
    'form' : form,
    'submitted' : submitted
    })

def TradableBonus(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/TradableBonus.html', {
    'form' : form,
    'submitted' : submitted
    })

def Trading_Instruments(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/Trading_Instruments.html', {
    'form' : form,
    'submitted' : submitted
    })

def Trading_Platforms(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/Trading_Platforms.html', {
    'form' : form,
    'submitted' : submitted
    })

def Trading_Tools(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/Trading_Tools.html', {
    'form' : form,
    'submitted' : submitted
    })

def TradingChart(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/TradingChart.html', {
    'form' : form,
    'submitted' : submitted
    })

def WhatIsForex(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/WhatIsForex.html', {
    'form' : form,
    'submitted' : submitted
    })

def WhatIsMetatrader(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/WhatIsMetatrader.html', {
    'form' : form,
    'submitted' : submitted
    })

def WhatIsPip(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/WhatIsPip.html', {
    'form' : form,
    'submitted' : submitted
    })

def Withdrawal_Option(request):
    submitted = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        user = request.POST.get('firstName')
        if form.is_valid():
           
           #send_mail(
            #        f'Welcome to marinaSavings bank' ,
             #       f'Dear {user}, if you are receiving this mail, you have successfully created an account.\
             #       \
             #        You will receive further instructions.', 
             #       settings.EMAIL_HOST_USER,
             #       [ user, 'businessplan@marinasaving.com'],#receivers email
             #       fail_silently=False

             #   )
            form.save()
            return HttpResponseRedirect("/?submitted=True")
        else:
            messages.info(request, 'Invalid Input')
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
                submitted = True
    return render(request, 'TradingEnglish/Withdrawal_Option.html', {
    'form' : form,
    'submitted' : submitted
    })





