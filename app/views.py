"""
Definition of views.
"""

from datetime import datetime
from django.shortcuts import render
from django.http import HttpRequest
from django.forms import forms

def home(request):
    """Renders the home page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/index.html',
        {
            'title':'Home Page',
            'year':datetime.now().year,
        }
    )

def contact(request):
    """Renders the contact page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/contact.html',
        {
            'title':'Contact',
            'message':'Your contact page.',
            'year':datetime.now().year,
        }
    )

def about(request):
    """Renders the about page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/about.html',
        {
            'title':'About',
            'message':'Your application description page.',
            'year':datetime.now().year,
        }
    )

def ListeProduitAdmin(request):
    assert isinstance(request,HttpRequest)
    return render(
        request,
        'ConnectionBase/ADMIN/ListeProduitAdmin.html',
        {
            #Insert Data of Liste Produit Here

            'Title': 'Liste Des Produit',
            'Table': 'Insert you table here',
            'date': datetime.now()
        }
    )

def FormulaireEnchereADMIN(request):
    assert isinstance(request,HttpRequest)
    return render(
        request,
        'ConnectionBase/ADMIN/FormulaireEnchere.html',
        {
            #Insert Data of Formulaire Enchere for ADMIN here
        }
    )

#def getLogin(request,forms):
#    if ((request.method)=='POST'):
        