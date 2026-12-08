from django.urls import path
from . import views


urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('specialite/<int:specialite_id>/', views.medecins_par_specialite, name='medecins_par_specialite'),
    path('inscription/', views.inscription, name='inscription'),
    path('medecin/<int:medecin_id>/', views.detail_medecin, name='detail_medecin'),
    path('reserver/<int:medecin_id>/', views.reserver, name='reserver'),
    path('mes-rdv/', views.mes_rendez_vous, name='mes_rdv'),
    path('mes-rendez-vous/', views.mes_rendez_vous, name='mes_rendez_vous'),
    path('profil/', views.profil, name='profil'),
    path('annuler/<int:rdv_id>/', views.annuler_rdv, name='annuler_rdv'),
    path('inscription-medecin/', views.inscription_medecin, name='inscription_medecin'),
    path('profil-medecin/', views.profil, name='profil_medecin'),
    path('modifier-profil/', views.modifier_profil, name='modifier_profil'),
    path('mes-patients/', views.mes_patients, name='mes_patients'),
    path('inscription-secretaire/', views.inscription_secretaire, name='inscription_secretaire'),
    path('tableau-secretaire/', views.tableau_secretaire, name='tableau_secretaire'),
    path('rdv/<int:rdv_id>/confirmer/', views.confirmer_rdv, name='confirmer_rdv'),
    path('rdv/<int:rdv_id>/refuser/', views.refuser_rdv, name='refuser_rdv'),
    path('gerer-rdv/', views.gerer_rendez_vous, name='gerer_rdv'),
    path('a-propos/', views.apropos, name='apropos'),
]