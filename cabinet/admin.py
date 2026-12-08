from django.contrib import admin
from .models import Specialite, Medecin, Disponibilite, RendezVous, Secretaire

admin.site.register(Specialite)
admin.site.register(Medecin)
admin.site.register(Disponibilite)
admin.site.register(RendezVous)
admin.site.register(Secretaire)