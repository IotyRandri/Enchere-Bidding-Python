"""
Definition of urls for ENCHERE.
"""

from datetime import datetime
from django.urls import path
from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
#from app import forms, views

from ConnectionBase import views


urlpatterns = [
    #path('', views.home, name='home'),
    #path('contact/', views.contact, name='contact'),
    #path('about/', views.about, name='about'),
    #path('login/',
    #     LoginView.as_view
    #     (
    #         template_name='app/login.html',
    #         authentication_form=forms.BootstrapAuthenticationForm,
    #         extra_context=
    #         {
    #             'title': 'Log in',
    #             'year' : datetime.now().year,
    #         }
    #     ),
    #     name='login'),
    #path('logout/', LogoutView.as_view(next_page='/'), name='logout'),
    #path('admin/', admin.site.urls),


    #Connection Base app
    path('',views.login,name='login'),
    path('checklogin/',views.checklogin,name='checklogin'),
    path('listeProduitAdmin/',views.listeProduitAdmin,name = 'listeProduitAdmin'),
    path('listeEnchereClient/',views.listeEnchereClient,name='listeEnchereClient'),
    path('AjoutProduitEnchere/<idProduittoInsert>',views.AjoutProduitEnchere,name='AjoutProduitEnchere'),
    path('FormulaireEnchere/<idProduittoInsert>',views.FormulaireEnchere,name='FormulaireEnchere'),
    path('FormulaireEnchereClient/<idEnchere>/<idPrixEnchere>',views.FormulaireEnchereClient,name='FormulaireEnchereClient'),
    path('InsertEnchereClient/',views.InsertEnchereClient,name='InsertEnchereClient'),
    path('DesistementClient/<idEnchere>',views.Desistement,name='DesistementClient'),
    path('FormulaireDesistementAdmin/<idDesistement>',views.FormulaireDesistementAdmin,name='FormulaireDesistementAdmin'),
    path('FormulaireDesistement/',views.FormulaireDesistement,name='FormulaireDesistement'),
    path('DesistementClient/',views.getNbHours,name='DesistementClient'),
    path('ReDesistementClient/',views.InsertionCautionClient,name='ReDesistementClient')

]
