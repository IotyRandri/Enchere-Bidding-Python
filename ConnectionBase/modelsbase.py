# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey has `on_delete` set to the desired behavior.
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models

from django.db import connection


class Adminlogin(models.Model):
    id = models.IntegerField(primary_key=True)
    email = models.CharField(max_length=20, blank=True, null=True)
    motdepasse = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'AdminLOGIN'


class Clientinfo(models.Model):
    id = models.IntegerField(primary_key=True)
    nom = models.CharField(db_column='Nom', max_length=20)  # Field name made lowercase.
    prenom = models.CharField(db_column='Prenom', max_length=20, blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='Email', unique=True, max_length=30, blank=True, null=True)  # Field name made lowercase.
    datenaissance = models.DateField(db_column='DateNaissance', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'CLIENTInfo'


class Clientlogin(models.Model):
    id = models.IntegerField(primary_key=True)
    idclient = models.ForeignKey(Clientinfo, models.DO_NOTHING, db_column='idClient', blank=True, null=True)  # Field name made lowercase.
    motdepasse = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'CLIENTLOGIN'


class Desistementadmin(models.Model):
    iddesistement = models.ForeignKey('Listedesistement', models.DO_NOTHING, db_column='idDesistement', blank=True, null=True)  # Field name made lowercase.
    datedesistement = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'DESISTEMENTADMIN'


class Enchere(models.Model):
    id = models.IntegerField(primary_key=True)
    idproduit = models.ForeignKey('Produitinfo', models.DO_NOTHING, db_column='idProduit', unique=True, blank=True, null=True)  # Field name made lowercase.
    datelimit = models.DateTimeField(blank=True, null=True)

    def getsequence(self,*args,**kwagrs):
        with connection.cursor() as cursor:
            cursor.execute('Select Next value for sq_enchere')
            value = cursor.fetchall()

        for v in value:
            return v[0]


    class Meta:
        managed = False
        db_table = 'ENCHERE'



class Produitinfo(models.Model):
    id = models.IntegerField(primary_key=True)
    nom = models.CharField(db_column='Nom', max_length=20, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'PRODUITInfo'


class Prixenchere(models.Model):
    id = models.IntegerField(primary_key=True)
    idenchere = models.ForeignKey(Enchere, models.DO_NOTHING, db_column='idEnchere', blank=True, null=True)  # Field name made lowercase.
    prixdebut = models.DecimalField(db_column='prixDebut', max_digits=18, decimal_places=0, blank=True, null=True)  # Field name made lowercase.
    prixplafond = models.DecimalField(db_column='prixPlafond', max_digits=18, decimal_places=0, blank=True, null=True)  # Field name made lowercase.

    def getsequence(self,*args,**kwagrs):
        with connection.cursor() as cursor:
            cursor.execute('Select Next value for sq_prixenchere')
            value = cursor.fetchall()

        for v in value:
            return v[0]

    class Meta:
        managed = False
        db_table = 'PrixEnchere'


class Prixproduit(models.Model):
    id = models.IntegerField(primary_key=True)
    idproduit = models.ForeignKey(Produitinfo, models.DO_NOTHING, db_column='idProduit', blank=True, null=True)  # Field name made lowercase.
    prix = models.DecimalField(db_column='Prix', max_digits=18, decimal_places=0, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'PrixProduit'


class Produitvendu(models.Model):
    id = models.IntegerField(primary_key=True)
    idenchere = models.ForeignKey(Enchere, models.DO_NOTHING, db_column='idEnchere', unique=True)  # Field name made lowercase.
    idclient = models.ForeignKey(Clientinfo, models.DO_NOTHING, db_column='idClient', blank=True, null=True)  # Field name made lowercase.
    prixclient = models.DecimalField(db_column='prixClient', max_digits=18, decimal_places=0, blank=True, null=True)  # Field name made lowercase.

    def getsequence(self,*args,**kwagrs):
        with connection.cursor() as cursor:
            cursor.execute('Select Next value for sq_produitvendu')
            value = cursor.fetchall()

        for v in value:
            return v[0]

    class Meta:
        managed = False
        db_table = 'ProduitVendu'


class Tauxquotidien(models.Model):
    id = models.IntegerField(primary_key=True)
    datetaux = models.DateField(db_column='DateTaux', blank=True, null=True)  # Field name made lowercase.
    typetaux = models.CharField(db_column='TypeTaux', max_length=50, blank=True, null=True)  # Field name made lowercase.
    taux = models.FloatField(db_column='Taux', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TAUXQUOTIDIEN'


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.BooleanField()
    username = models.CharField(unique=True, max_length=150)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.BooleanField()
    is_active = models.BooleanField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user', 'group'),)


class AuthUserUserPermissions(models.Model):
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user', 'permission'),)


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.SmallIntegerField()
    change_message = models.TextField()
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'

class Listedesistement(models.Model):
    iddesistement = models.IntegerField(db_column='idDesistement', primary_key=True)  # Field name made lowercase.
    idenchere = models.ForeignKey(Enchere, models.DO_NOTHING, db_column='idEnchere', unique=True)  # Field name made lowercase.
    idclient = models.ForeignKey(Clientinfo, models.DO_NOTHING, db_column='idClient', unique=True)  # Field name made lowercase.

    def getsequence(self,*args,**kwagrs):
        with connection.cursor() as cursor:
            cursor.execute('Select Next value for sq_DesistementClient')
            value = cursor.fetchall()

        for v in value:
            return v[0]

    class Meta:
        managed = False
        db_table = 'listeDESISTEMENT'


class Listeenchereclient(models.Model):
    id = models.IntegerField(primary_key=True)
    idenchereprix = models.ForeignKey(Prixenchere, models.DO_NOTHING, db_column='idEncherePrix', blank=True, null=True)  # Field name made lowercase.
    idclient = models.ForeignKey(Clientinfo, models.DO_NOTHING, db_column='idClient', blank=True, null=True)  # Field name made lowercase.
    prixclient = models.DecimalField(db_column='prixClient', max_digits=18, decimal_places=0, blank=True, null=True)  # Field name made lowercase.

    def getsequence(self,*args,**kwagrs):
        with connection.cursor() as cursor:
            cursor.execute('Select Next value for sq_listeenchereclient')
            value = cursor.fetchall()

        for v in value:
            return v[0]

    class Meta:
        managed = False
        db_table = 'listeEnchereClient'

class desistementClient:
    iddesistement = models.IntegerField(primary_key=True)
    idenchere = models.ForeignKey(Enchere,models.DO_NOTHING, db_column='idEnchere', unique=True)
    idclient = models.ForeignKey(Clientinfo,models.DO_NOTHING, db_column='idClient', unique=True)
    nom = models.CharField(db_column='Nom', max_length=20)
    login = models.CharField(db_column='login', unique=True, max_length=30, blank=True, null=True)
    nbhoursdesistement = models.DateTimeField()

class Redesistementclient(models.Model):
    idenchere = models.ForeignKey(Enchere, models.DO_NOTHING, db_column='idEnchere', unique=True, blank=True, null=True)  # Field name made lowercase.
    idclient = models.ForeignKey(Clientinfo, models.DO_NOTHING, db_column='idClient', unique=True, blank=True, null=True)  # Field name made lowercase.
    prixclient = models.DecimalField(db_column='prixClient', max_digits=18, decimal_places=0, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'redesistementclient'

