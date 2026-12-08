from django.db import models

from django.db import models
from django.contrib.auth.models import User

class Specialite(models.Model):
    nom = models.CharField(max_length=100)
    icone = models.CharField(max_length=10, default="🩺")
    description = models.TextField(blank=True)
    duree_consultation = models.IntegerField(default=30, help_text="Durée en minutes")

    def __str__(self):
        return self.nom

class Medecin(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    specialite = models.ForeignKey(Specialite, on_delete=models.CASCADE)
    numero_ordre = models.CharField(max_length=50, unique=True)
    photo = models.ImageField(upload_to='medecins/', blank=True, null=True)
    description = models.TextField(blank=True)
    telephone = models.CharField(max_length=20, blank=True)
    tarif = models.IntegerField(default=10000)
    document = models.FileField(upload_to='documents_medecins/', null=True, blank=True)
    est_valide = models.BooleanField(default=False)

    def __str__(self):
        return f"Dr. {self.user.first_name} {self.user.last_name}"

class Disponibilite(models.Model):
    JOURS = [
        ('Lundi','Lundi'),('Mardi','Mardi'),('Mercredi','Mercredi'),
        ('Jeudi','Jeudi'),('Vendredi','Vendredi'),('Samedi','Samedi'),
    ]
    medecin = models.ForeignKey(Medecin, on_delete=models.CASCADE)
    jour = models.CharField(max_length=20, choices=JOURS)
    heure_debut = models.TimeField()
    heure_fin = models.TimeField()

    def __str__(self):
        return f"{self.medecin} - {self.jour} {self.heure_debut} à {self.heure_fin}"
class Secretaire(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    medecin = models.ForeignKey(Medecin, on_delete=models.CASCADE, null=True, blank=True)
    telephone = models.CharField(max_length=20, blank=True)
    photo = models.ImageField(upload_to='secretaires/', blank=True, null=True)
    
    def __str__(self):
        return f"Secrétaire {self.user.username}"


class RendezVous(models.Model):
    STATUTS = [('confirme','Confirmé'),('annule','Annulé'),('termine','Terminé')]
    patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='rdv_patient')
    medecin = models.ForeignKey(Medecin, on_delete=models.CASCADE)
    date = models.DateField()
    heure = models.TimeField()
    motif = models.TextField(blank=True)
    statut = models.CharField(max_length=20, choices=STATUTS, default='confirme')
    date_creation = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('medecin', 'date', 'heure')

    def __str__(self):
        return f"{self.patient.username} - {self.medecin} - {self.date} {self.heure}"
