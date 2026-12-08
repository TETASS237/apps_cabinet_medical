from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Specialite, Medecin,  Secretaire, Disponibilite, RendezVous

from datetime import datetime, date, timedelta
from django.contrib.auth.decorators import login_required

from .forms import InscriptionForm, InscriptionMedecinForm, InscriptionPatientForm, InscriptionSecretaireForm, ReservationForm, ModifierMedecinForm
@login_required
def profil(request):
    try:
        medecin = Medecin.objects.get(user=request.user)
        return render(request, 'cabinet/profil.html', {'medecin': medecin})
    except Medecin.DoesNotExist:
        return render(request, 'cabinet/profil.html', {})


def accueil(request):
    specialites = Specialite.objects.all()
    return render(request, 'cabinet/accueil.html', {'specialites': specialites})

def medecins_par_specialite(request, specialite_id):
    specialite = get_object_or_404(Specialite, id=specialite_id)
    medecins = Medecin.objects.filter(specialite=specialite)
    return render(request, 'cabinet/medecins.html', {'specialite': specialite, 'medecins': medecins})

def inscription(request):
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('accueil')
    else:
        form = InscriptionForm()
    return render(request, 'cabinet/inscription.html', {'form': form})

@login_required
def detail_medecin(request, medecin_id):
    medecin = get_object_or_404(Medecin, id=medecin_id)
    return render(request, 'cabinet/detail_medecin.html', {'medecin': medecin})

@login_required
def reserver(request, medecin_id):
    medecin = get_object_or_404(Medecin, user_id=medecin_id)
    date_choisie = request.GET.get('date')
    creneaux = []

    if date_choisie:
        date_obj = datetime.strptime(date_choisie, '%Y-%m-%d').date()
        dispos = Disponibilite.objects.filter(medecin=medecin, jour=date_obj.weekday())
        for d in dispos:
            h = d.heure_debut
            while h < d.heure_fin:
                heure_str = h.strftime('%H:%M')
                if not RendezVous.objects.filter(medecin=medecin, date=date_obj, heure=heure_str).exclude(statut='annule').exists():
                    creneaux.append(heure_str)
                h = (datetime.combine(date_obj, h) + timedelta(minutes=30)).time()

    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            heure_str = form.cleaned_data['heure']
            rdv = RendezVous(
                patient=request.user,
                medecin=medecin,
                date=form.cleaned_data['date'],
                heure=heure_str,
                motif=form.cleaned_data['motif'],
                statut='en_attente'
            )
            rdv.save()
            messages.success(request, "Rendez-vous demandé !")
            return redirect('mes_rdv')
    else:
       
        if date_choisie:
            form = ReservationForm(initial={'date': date_choisie})
        else:
            form = ReservationForm()

    return render(request, 'cabinet/reserver.html', {
        'medecin': medecin,
        'form': form,
        'creneaux': creneaux,
        'date_choisie': date_choisie
    })

@login_required
def mes_rendez_vous(request):
   
    if hasattr(request.user, 'medecin'):
        rdvs = RendezVous.objects.filter(medecin__user=request.user).order_by('-date')
  
    else:
        rdvs = RendezVous.objects.filter(patient=request.user).order_by('-date')

    return render(request, 'cabinet/mes_rdv.html', {'rdvs': rdvs})

@login_required
def annuler_rdv(request, rdv_id):
    rdv = get_object_or_404(RendezVous, id=rdv_id, patient=request.user)
    rdv.statut = 'annule'
    rdv.save()
    messages.success(request, "Rendez-vous annulé.")
    return redirect('mes_rdv')

# from .forms import InscriptionMedecinForm
# from .models import Medecin

def inscription_medecin(request):
    if request.method == 'POST':
        form = InscriptionMedecinForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            Medecin.objects.create(
                user=user,
                specialite=form.cleaned_data['specialite'],
                numero_ordre=form.cleaned_data['numero_ordre'],
                telephone=form.cleaned_data['telephone'],
                tarif=form.cleaned_data['tarif'],
                description=form.cleaned_data['description'],
                photo=form.cleaned_data.get('photo'),
                document=form.cleaned_data.get('document'),
                est_valide=False
            )
            messages.success(request, "Compte médecin créé ! Envoie ton diplôme. Un admin va vérifier ton document avant de te valider.")
            return redirect('login')
    else:
        form = InscriptionMedecinForm()
    return render(request, 'cabinet/inscription_medecin.html', {'form': form})
@login_required
def modifier_profil(request):
    medecin = get_object_or_404(Medecin, user=request.user)

    if request.method == 'POST':
        form = ModifierMedecinForm(request.POST, request.FILES, instance=medecin)
        if form.is_valid():
         
            request.user.first_name = form.cleaned_data['first_name']
            request.user.last_name = form.cleaned_data['last_name']
            request.user.save()

            form.save()
            return redirect('profil')
    else:
        form = ModifierMedecinForm(instance=medecin, initial={
            'first_name': request.user.first_name,
            'last_name': request.user.last_name,
        })

    return render(request, 'cabinet/modifier_profil.html', {'form': form, 'medecin': medecin})
@login_required
def mes_patients(request):
    
    if hasattr(request.user, 'profil') and request.user.profil.role == 'secretaire' or hasattr(request.user, 'secretaire'):
        rdvs = RendezVous.objects.all().order_by('-date', '-heure')
        medecin = None
    else:
        
        medecin = Medecin.objects.get(user=request.user)
        rdvs = RendezVous.objects.filter(medecin=medecin).order_by('-date', '-heure')

    patients = []
    deja_vu = []
    for r in rdvs:
        if r.patient.id not in deja_vu:
            deja_vu.append(r.patient.id)
            patients.append(r.patient)

    return render(request, 'cabinet/mes_patients.html', {
        'medecin': medecin,
        'patients': patients,
        'rdvs': rdvs,
    })
def inscription_secretaire(request):
       
    if not request.user.is_superuser and not request.user.is_staff:
        return redirect('accueil')
    if request.method == 'POST':
        form = InscriptionSecretaireForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.first_name = form.cleaned_data['first_name']
            user.last_name = form.cleaned_data['last_name']
            user.email = form.cleaned_data['email']
            user.save()
            Secretaire.objects.create(
                user=user,
                medecin=form.cleaned_data['medecin'],
                telephone=form.cleaned_data['telephone']
            )
            return redirect('connexion')
    else:
        form = InscriptionSecretaireForm()
    return render(request, 'cabinet/inscription_secretaire.html', {'form': form})

@login_required
def tableau_secretaire(request):
    secretaire = Secretaire.objects.get(user=request.user)
    rdvs = RendezVous.objects.filter(medecin=secretaire.medecin).order_by('date', 'heure')
    return render(request, 'cabinet/tableau_secretaire.html', {
        'secretaire': secretaire,
        'rdvs': rdvs,
    })

def confirmer_rdv(request, rdv_id):
    rdv = get_object_or_404(RendezVous, id=rdv_id, medecin__user=request.user)
    rdv.statut = 'confirme'
    rdv.save()
    return redirect('mes_rdv')

def refuser_rdv(request, rdv_id):
    rdv = get_object_or_404(RendezVous, id=rdv_id, medecin__user=request.user)
    rdv.statut = 'annule'
    rdv.save()
    return redirect('mes_rdv')

def gerer_rendez_vous(request):
    rdvs = RendezVous.objects.all().order_by('-date')
    return render(request, 'cabinet/gerer_rdv.html', {'rdvs': rdvs})

def apropos(request):
    from .models import Secretaire
    secretaires = Secretaire.objects.all()
    return render(request, 'cabinet/apropos.html', {'secretaires': secretaires})