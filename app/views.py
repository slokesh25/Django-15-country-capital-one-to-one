from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

from app.models import *

def Insert_country(request):
    ci=int(input('enter country id:'))
    cn=input('enter country name:')
    Tco=Country.objects.get_or_create(Country_id=ci,Country_name=cn)

def Insert_capital(request):
    ci=int(input('enter country id:'))
    lco=Country.objects.filter(Country_id=ci)
    if lco:
        cid=lco[0]
        caid=int(input('enter caplita id:'))
        can=input('enter capital name:')
        Tca=Capital.objects.get_or_create(Country_id=cid,Capital_id=caid,Capital_name=can)
    else:
        return HttpResponse('this country id is not present')
    
def display_country(request):
    QSLCO = Country.objects.all().select_related()
    d = {'QSLCO': QSLCO}
    return render(request, 'country.html', d)
