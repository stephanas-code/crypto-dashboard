from django.urls import path
from .views import *
from django.contrib.auth import views as auth_views


urlpatterns =[
    
    #TradingEnglish
    path('', Index, name='Index'),
    path('Accounts', Accounts, name='Accounts'),
    path('Education', Education, name='Education'),
    path('Licenses', Licenses, name='Licenses'),
    path('Partners', Partners, name='Partners'),
    path('Start', Start, name='Start'),
    path('About', About, name='About'),
    path('Trading', Trading, name='Trading'),
    
    path('ClassicAccount', ClassicAccount, name='ClassicAccount'),
    path('ClassicPro', ClassicPro, name='ClassicPro'),
    path('CompanyProfile', CompanyProfile, name='CompanyProfile'),
    path('ContactUs', ContactUs, name='ContactUs'),
    path('CreditBonus', CreditBonus, name='CreditBonus'),
    path('Cryptocurrency', Cryptocurrency, name='Cryptocurrency'),
    path('Deposit_Option', Deposit_Option, name='Deposit_Option'),
    path('ECNAccount', ECNAccount, name='ECNAccount'),
    path('ECNPro', ECNPro, name='ECNPro'),
    path('EconomicCalendar', EconomicCalendar, name='EconomicCalendar'),
    path('Forex_Calculator', Forex_Calculator, name='Forex_Calculator'),
    path('forex', forex, name='forex'),
    path('Fx_Bonuses_and_Promotions', Fx_Bonuses_and_Promotions, name='Fx_Bonuses_and_Promotions'),
    path('Index_2', Index_2, name='Index_2'),
    path('Indices', Indices, name='Indices'),
    path('IntroducingBroker', IntroducingBroker, name='IntroducingBroker'),
    path('LegalDocument', LegalDocument, name='LegalDocument'),
    path('MetalsEnergies', MetalsEnergies, name='MetalsEnergies'),
    path('MicroAccount', MicroAccount, name='MicroAccount'),
    path('MT4Android', MT4Android, name='MT4Android'),
    path('MT4Desktop', MT4Desktop, name='MT4Desktop'),
    path('MT4IPhone', MT4IPhone, name='MT4IPhone'),
    path('OurMission', OurMission, name='OurMission'),
    path('PartnerAdvantages', PartnerAdvantages, name='PartnerAdvantages'),
    path('PartnerContact', PartnerContact, name='PartnerContact'),
    path('PartnerMarketingTools', PartnerMarketingTools, name='PartnerMarketingTools'),
    path('PartnerType', PartnerType, name='PartnerType'),
    path('Prime', Prime, name='Prime'),
    path('PrimeAccount', PrimeAccount, name='PrimeAccount'),
    path('ProgramsRegional', ProgramsRegional, name='ProgramsRegional'),
    path('ProgramsWhitelabel', ProgramsWhitelabel, name='ProgramsWhitelabel'),
    path('RetailAccount', RetailAccount, name='RetailAccount'),
    path('Fx_Bonuses_and_Promotions', Fx_Bonuses_and_Promotions, name='Fx_Bonuses_and_Promotions'),    
    path('SecurityFunds', SecurityFunds, name='SecurityFunds'),
    path('Shares', Shares, name='Shares'),
    path('Start_Copying', Start_Copying, name='Start_Copying'),
    path('TopFundManager', TopFundManager, name='TopFundManager'),
    path('TradableBonus', TradableBonus, name='TradableBonus'),
    path('Trading_Instruments', Trading_Instruments, name='Trading_Instruments'),
    path('Trading_Platforms', Trading_Platforms, name='Trading_Platforms'),
    path('Trading_Tools', Trading_Tools, name='Trading_Tools'),
    path('TradingChart', TradingChart, name='TradingChart'),
    path('WhatIsForex', WhatIsForex, name='WhatIsForex'),
    path('WhatIsMetatrader', WhatIsMetatrader, name='WhatIsMetatrader'),
    path('WhatIsPip', WhatIsPip, name='WhatIsPip'),
    path('Withdrawal_Option', Withdrawal_Option, name='Withdrawal_Option'),
   


]   