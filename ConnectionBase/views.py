from django.shortcuts import render
from django.shortcuts import redirect
from django.http import HttpRequest
from django.http import HttpResponse
from django.db import connection
from datetime import datetime
from datetime import timedelta
from ConnectionBase.modelsbase import Enchere,Produitinfo,Prixenchere,Listeenchereclient,Clientinfo,Listedesistement,Desistementadmin,desistementClient,Produitvendu,Redesistementclient
#import pyodbc

# Create your views here.

def checklogin(request):
    assert isinstance(request,HttpRequest)

    #Get User data for Login

    emailuser = request.POST['email']
    motdepasseuser = request.POST['motdepasse']


    #Manual Select

    admin  = []
    client = []


    with connection.cursor() as cursor :
        cursor.execute('Select * from adminlogin where email=%s and motdepasse=%s',[emailuser,motdepasseuser])
        admin = fetchalldict(cursor)


     #Condition to redirect to admin or client

    if (len(admin)>0):
        return redirect('/listeProduitAdmin/')
    else:
        with connection.cursor() as cursor :
            cursor.execute('Select * from loginClient where email=%s and motdepasse=%s',[emailuser,motdepasseuser])
            client = fetchalldict(cursor)

        if (len(client)>0):

            for c in client:

                print(c['id'])
                print(c['Nom'])
                print(c['email'])
                print(c['motdepasse'])
                request.session['idClient'] = c['id']
            return redirect('/listeEnchereClient/')
        else:

            return HttpResponse("Credentials Invalid")

        #return render(
        #    request,
        #    'ConnectionBase/Login.html',
        #    {
        #        'admin': admin,
        #        'client': client
        #        }
        #    )


def login(request):
    assert isinstance(request,HttpRequest)
    return render(
        request,
        'ConnectionBase/Login.html'
        )

def listeProduitAdmin(request):
    assert isinstance(request,HttpRequest)

    #listeProduits = listeProduit.objects.raw('Select * from listeProduit')

    listeProduits = []

    with connection.cursor() as cursor :
        cursor.execute('Select * from ListeProduit')
        listeProduits = fetchalldict(cursor)


    #Get Liste Desistement from Model
    #listeDesistement = Listedesistement.objects.all().values()

    #Get Liste Desistement to Approve
    listeDesistementtoApprove = []

    with connection.cursor() as cursor :
        cursor.execute('Select * from desistementclient where idDesistement not in(Select idDesistement from desistementclientapprouvee)')
        listeDesistementtoApprove = fetchalldict(cursor)


    #Get Liste Desistement Approuvee from Views
    listeDesistementApproved = []

    with connection.cursor() as cursor :
        cursor.execute('Select * from desistementclientapprouvee')
        listeDesistementApproved = fetchalldict(cursor)


    #Get Liste Enchere En Cours
    listeEnchereencours = []
    with connection.cursor() as cursor:
        cursor.execute("Select * from checkVendu where idEnchere not in (Select idEnchere from ProduitVendu) and idEnchere not in (Select idEnchere from redesistementclient)")
        listeEnchereencours = fetchalldict(cursor)

    #Get Liste Produit Vendu
    listeproduitvendu = []
    with connection.cursor() as cursor:
        cursor.execute("Select * from listeproduitvendu")
        listeproduitvendu = fetchalldict(cursor)




    return render(
        request,
        'ConnectionBase/ADMIN/listeProduitAdmin.html',
        {
            'Title': 'Liste Des Produits',
            'listeProduit' :listeProduits,
            'listeDesistementApproved' : listeDesistementApproved,
            'listeEnchereEnCours' : listeEnchereencours,
            'listeDesistementtoApprove': listeDesistementtoApprove,
            'listeProduitVendu'  : listeproduitvendu
        },
        )

def fetchalldict(cursor):
    "Return all rows from a cursor as a dictionnary with cursor as argument"

    columns = [col[0] for col in cursor.description]
    return [
        dict(zip(columns,row))
        for row in cursor.fetchall()
        ]

def listeEnchereClient(request):
    assert isinstance(request,HttpRequest)

    listeEnchere = []

    with connection.cursor() as cursor:
        cursor.execute("select * from listeProduitEnchere where idEnchere not in (select idEnchere from ProduitVendu)")
        listeEnchere = fetchalldict(cursor)


    listeEnchereencours = []

    with connection.cursor() as cursor:
        cursor.execute("Select * from checkVendu where idEnchere not in (Select idEnchere from ProduitVendu) and idEnchere not in (Select idEnchere from redesistementclient)")
        listeEnchereencours = fetchalldict(cursor)


    return render(
        request,
        'ConnectionBase/CLIENT/listeProduitEnchere.html',
        {
            'Title' : 'Liste Des Encheres',
            'listeEnchere' : listeEnchere,
            'listeEnchereEnCours' : listeEnchereencours
        }
        )

def AjoutProduitEnchere(request,idProduittoInsert):
    assert isinstance(request,HttpRequest)

    #datelimit = datetime.strftime(request.POST['datelimit'],'%Y-%m-%d %H:%M:%S')

    #print(datelimit)

    #with connection.cursor() as cursor:
    #    responseenchere = cursor.execute("Insert into Enchere(idProduit,datelimit) values(%s,%s)",[idEnchere,datelimit])

    datelimitform = request.POST['datelimit']
    prixDebutform = request.POST['prixDebut']
    prixPlafondform = request.POST['prixPlafond']

    ProduitInfo = Produitinfo.objects.get(pk=idProduittoInsert)

    print(datelimitform)
    print(prixDebutform)
    print(prixPlafondform)

    print(ProduitInfo)

    enchere = Enchere(datelimit= datelimitform)

    #Get next Value sequence
    id = enchere.getsequence()

    print("valeur sequence :"+str(id))

    enchere.id = int(str(id))
    enchere.idproduit = ProduitInfo
    response = enchere.save()

    idencheredb = Enchere.objects.get(idproduit=idProduittoInsert)


    prixenchere = Prixenchere(idenchere = idencheredb ,prixdebut = prixDebutform,prixplafond = prixPlafondform)

    #Get Next Value Sequence
    idprixenchere = prixenchere.getsequence()

    prixenchere.id = int(str(idprixenchere))
    prixenchere.save()

    return HttpResponse(response)

def FormulaireEnchere(request,idProduittoInsert):
    assert isinstance(request,HttpRequest)

    request.session['idEnchere'] = idProduittoInsert

    print(request.session['idEnchere'])

    return render(
        request,
        'ConnectionBase/ADMIN/FormulaireEnchere.html',
        {
            'Title' : 'Formulaire Enchere',
            'idEnchere' : idProduittoInsert    
        }
        )

def FormulaireEnchereClient(request,idEnchere,idPrixEnchere):
    #Function called after Bid is selected
    assert isinstance(request,HttpRequest)

    #Get Values from liste and create sesssions

    idClient = request.session['idClient']
    idEnchere = int(idEnchere)
    request.session['idEnchere'] = idEnchere
    idPrixEnchere = int(idPrixEnchere)
    request.session['idPrixEnchere'] = idPrixEnchere

    print("idClient "+str(idClient))
    print("idEnchere "+str(idEnchere))
    print("idPrixEnchere "+str(idPrixEnchere))

    checkvendu = []
    with connection.cursor() as cursor:
        cursor.execute("Select * from listeProduitEnchere where idEnchere=%s",[idEnchere])
        checkvendu = fetchalldict(cursor)
        #print(checkvendu)

    for listenchere in checkvendu:
        print(listenchere)
    #Get Date Limit Produit 
        if (datetime.now()>listenchere['datelimit']):
            #produitvendu = 
            return HttpResponse("Produit Vendu")
        else:
            break

    #get Date Limit Desistement Client

    redesistementclient = []
    with connection.cursor() as cursor:
        cursor.execute("Select * from redesistementclient where idClient=%s and idEnchere=%s",[idClient,idEnchere])
        redesistementclient = fetchalldict(cursor)

    print("Liste Redesistement")
    print(redesistementclient)

    if (len(redesistementclient)>0):
        for listeredesistement in redesistementclient:
            print (listeredesistement)
            if(idEnchere==listeredesistement['idEnchere']):
                return HttpResponse("Impossible d'effectuer une Enchere ; Ban permanent")
            else:
                break
                
    desistementclient = []
    with connection.cursor() as cursor:
        cursor.execute("Select * from desistementclientapprouvee where idClient=%s and idEnchere=%s",[idClient,idEnchere])
        desistementclient = fetchalldict(cursor)

        if (len(desistementclient)>0):
            for dsclient in desistementclient:
                if (datetime.now()<dsclient['NbHoursDesistement']):
                    print(dsclient)

                    #Get Liste Enchere
                    listeencherennotinDesistement = 0
                    with connection.cursor() as cursor:
                        cursor.execute("Select idEnchere,idClient,Nom,prixClient from checkvendu where (datelimit>GETDATE()) and idEnchere not in (Select idEnchere from desistementclientapprouvee) and idClient=%s and idEnchere not in (Select idEnchere from ProduitVendu) group by idEnchere,idClient,Nom,prixClient",[idClient])
                        listeencherennotinDesistement = fetchalldict(cursor)

                    #Get Max Prix from Encheres

                    #Get 10% from prixMaxClientEnchere

                    listePrixMaxClient = []
                    listeCaution = []
                    prixCautionTouteEnchere = 0
                    print("Prix Max Client par Enchere")
                    idEnchereredesistement = 0
                    for l in listeencherennotinDesistement:
                        listePrixMaxClient += [l['prixClient']]
                        listeCaution += (float([l['prixClient']]) * (10/100))
                        prixCautionTouteEnchere += l['prixClient'] * (10/100)
                        
                    print(listePrixMaxClient)
                    print(listePrixCaution)

                            
                            #if (l['idEnchere'] == )


                    #insert prix into Session to use in Insert Caution
                    

                    #Redirect to Page Desistement Client
                    return render(
                        request,
                        'ConnectionBase/CLIENT/DesistementClient.html',
                        {
                            'Paragraphe' : "Impossible d'effectuer une enchere, vous etes banni jusqu'au "+str(dsclient['NbHoursDesistement']),
                            'listeEncherenotindesistement': listeencherennotinDesistement,
                            'listeCaution' : listeCaution,
                            'prixCautionTouteEnchere' : prixCautionTouteEnchere
                        }
                        )
                else:
                    
                    return render(
                        request,
                        'ConnectionBase/CLIENT/FormulaireEnchere.html',
                        {
                            'Title':'Formulaire Enchere Client',
                            'idClient' : idClient
                        }
                        )
        else:
            return render(
                        request,
                        'ConnectionBase/CLIENT/FormulaireEnchere.html',
                        {
                            'Title':'Formulaire Enchere Client',
                            'idClient' : idClient
                        }
                        )


def InsertionCautionClient(request):
    assert isinstance(request,HttpRequest)

    prixCautionClient = int(request.POST['prixCaution'])

    idClient = request.session['idClient']

    #Get prix from session


    #Check if prix = 10%
        #then insert

    desistementclient = []
    with connection.cursor() as cursor:
        cursor.execute("Select * from desistementclientapprouvee where idClient=%s",[idClient])
        desistementclient = fetchalldict(cursor)

        for liste in desistementclient:
            print(liste)
            idEnchere = liste['idEnchere']


    enchere = Enchere.objects.get(pk=idEnchere)

    client = Clientinfo.objects.get(pk = idClient)

    print("Enchere :")
    print(enchere.id)
    print(enchere.idproduit)
    print(enchere.datelimit)
    print("Client :")
    print(client.id)
    print(client.email)


    #Insert into Table reDesistementClient

    redesistementclient = Redesistementclient(idenchere = enchere,idclient = client,prixclient = prixCautionClient )
    redesistementclient.save()

    return HttpResponse("Redesistement Effectuee")
    




def InsertEnchereClient(request):
    assert isinstance(request,HttpRequest)

    prixClient = int(request.POST['prixClient'])
    idClient = int(request.session['idClient'])
    idEnchere = int(request.session['idEnchere'])

    print("idClient : "+str(idClient))
    print("idEnchere : "+str(request.session['idEnchere']))
    print("Prix Client: "+str(prixClient))

    #Get prixDebut Enchere
    prixdepart = 0
    with connection.cursor() as cursor:
        cursor.execute("Select prixDebut from listeproduitenchere where idEnchere=%s",[idEnchere])
        result = cursor.fetchone()
        prixdepart = result[0]

        print("Prix Depart Enchere id"+str(idEnchere)+" is "+str(prixdepart))

    if (prixClient<prixdepart):
        return HttpResponse("Prix Inferieur au Prix de Depart Enchere : "+str(prixdepart))

    #Get Max from listeEnchere

    prixmax = 0
    with connection.cursor() as cursor:
        cursor.execute("Select max(prixClient) as prixmax from checkvendu where idEnchere=%s",[idEnchere])
        result = cursor.fetchone()
        prixmax = result[0]

        print("Prix Max Enchere id"+str(idEnchere)+" is "+str(prixmax))

    #Get Prix Plafond Produit

    prixplafond = 0
    with connection.cursor() as cursor:
        cursor.execute("Select prixplafond from checkvendu where idEnchere=%s",[idEnchere])
        result = cursor.fetchone()
        if (result!=None):
            prixplafond = result[0]

        print("Prix Plafond Produit Enchere id"+str(idEnchere)+" is "+str(prixplafond))

    #Check if prixplafond is 0 to insert new data
    if (prixplafond == 0):
        prixenchere = Prixenchere.objects.get(idenchere = idEnchere) 

        clientinfo = Clientinfo.objects.get(pk=idClient)

        enchereclient = Listeenchereclient()
        id = enchereclient.getsequence()
        enchereclient.id = id
        enchereclient.idenchereprix = prixenchere
        enchereclient.idclient = clientinfo
        enchereclient.prixclient = prixClient

        enchereclient.save()


        return HttpResponse("Prix Tenu En Compte")

    else:
    #Insert Produit Vendu if PrixPlafond is reached
        if (prixClient>=prixplafond):
            enchere = Enchere.objects.get(pk = idEnchere)
            clientinfo = Clientinfo.objects.get(pk = idClient)
            produitvendu = Produitvendu(idenchere = enchere,idclient = clientinfo ,prixclient = prixplafond)
            produitvendu.id = produitvendu.getsequence()
            produitvendu.save()


            return HttpResponse("Produit Vendu")

        if (prixClient<=prixmax):
            return HttpResponse("Prix Inferieur au dernier prix Enchere :"+str(prixmax))
        else:
            prixenchere = Prixenchere.objects.get(idenchere = idEnchere) 

            clientinfo = Clientinfo.objects.get(pk=idClient)

            enchereclient = Listeenchereclient()
            id = enchereclient.getsequence()
            enchereclient.id = id
            enchereclient.idenchereprix = prixenchere
            enchereclient.idclient = clientinfo
            enchereclient.prixclient = prixClient

            response = enchereclient.save()


            return HttpResponse("Prix Tenu En Compte")

def Desistement(request,idEnchere):
    idClient = int(request.session['idClient'])

    client = Clientinfo.objects.get(pk=idClient)

    enchere = Enchere.objects.get(pk = idEnchere )

    desistement = Listedesistement()
    desistement.iddesistement = desistement.getsequence()
    desistement.idenchere = enchere
    desistement.idclient = client

    response = desistement.save()

    return HttpResponse(response)

def FormulaireDesistementAdmin(request,idDesistement):
    assert isinstance(request,HttpRequest)

    request.session['idDesistement'] = int(idDesistement)

    return redirect('/FormulaireDesistement/')

def FormulaireDesistement(request):

    idDesistement = request.session['idDesistement']

    print("idDesistement : "+str(idDesistement))

    return render(
        request,
        'ConnectionBase/ADMIN/FormulaireDesistement.html',
        )

def getNbHours(request):
    assert isinstance(request,HttpRequest)

    nbHours = int(request.POST['nbhours'])
    idDesistement = request.session['idDesistement']

    datedesistementclient = datetime.now()+timedelta(hours=nbHours)

    listeDesistement = Listedesistement.objects.get(pk=idDesistement)

    desistementadmin = Desistementadmin(iddesistement = listeDesistement,datedesistement = datedesistementclient)
    response = desistementadmin.save()

    return HttpResponse(response)






    


