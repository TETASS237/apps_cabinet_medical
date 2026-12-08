from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Medecin, Specialite

class InscriptionForm(UserCreationForm):
    first_name = forms.CharField(label="Prénom")
    last_name = forms.CharField(label="Nom")
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

class ReservationForm(forms.Form):
    date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}), label="Date")
    heure = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time'}), label="Heure")
    motif = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), label="Motif de consultation")


class InscriptionMedecinForm(UserCreationForm):
    first_name = forms.CharField(label="Prénom")
    last_name = forms.CharField(label="Nom")
    email = forms.EmailField(label="Email")
    specialite = forms.ModelChoiceField(queryset=Specialite.objects.all(), label="Spécialité")
    numero_ordre = forms.CharField(label="N° Ordre des Médecins")
    telephone = forms.CharField(label="Téléphone")
    tarif = forms.DecimalField(label="Tarif consultation (FCFA)")
    description = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), label="Présentation")
    photo = forms.ImageField(label="Ta PHOTO de profil", required=False)
    document = forms.FileField(label="PHOTO / PDF de ton DIPLÔME", help_text="On vérifie ça avant de valider ton compte")

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

class ModifierMedecinForm(forms.ModelForm):
    first_name = forms.CharField(label="Prénom", required=False)
    last_name = forms.CharField(label="Nom", required=False)

    class Meta:
        model = Medecin
        fields = ['photo', 'specialite', 'numero_ordre', 'telephone', 'description', 'tarif']

# class InscriptionSecretaireForm(UserCreationForm):
#     first_name = forms.CharField(label="Prénom")
#     last_name = forms.CharField(label="Nom")
#     email = forms.EmailField(label="Email")
#     telephone = forms.CharField(label="Téléphone", required=False)

    # class Meta:
    #     model = User
    #     fields = ['photo', 'specialite', 'numero_ordre', 'telephone', 'description', 'tarif']
      

class InscriptionPatientForm(UserCreationForm):
    first_name = forms.CharField(label="Prénom")
    last_name = forms.CharField(label="Nom")
    email = forms.EmailField(label="Email")
    telephone = forms.CharField(label="Téléphone", required=False)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

class InscriptionSecretaireForm(UserCreationForm):
    first_name = forms.CharField(label="Prénom")
    last_name = forms.CharField(label="Nom")
    email = forms.EmailField(label="Email")
    telephone = forms.CharField(label="Téléphone", required=False)
    medecin = forms.ModelChoiceField(queryset=Medecin.objects.all(), label="Médecin pour lequel elle travaille")

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']