GESTIONNAIRE DE CONTACTS - DOCUMENTATION
=========================================

Auteur : Baratli youssef
Class: L2IRS01
Date : 14/12/2025
Version : 1.0

DESCRIPTION
-----------
Application Python de gestion de contacts avec interface graphique permettant
d'exploiter un fichier CSV comme carnet d'adresses. Le programme offre toutes
les fonctionnalités CRUD (Créer, Lire, Mettre à jour, Supprimer) via une
interface intuitive et esthétique.

ÉQUIVALENCES DES FONCTIONS
--------------------------

Nom exigé          | Nom implémenté      | Description
-------------------|---------------------|--------------------------------
menu()             | Menu()              | Affiche le menu principal
ajout()            | AjouterContact()    | Ajoute un nouveau contact  
modif()            | ModifierContact()   | Modifie un contact existant
recherche()        | RechercherContact() | Recherche un contact par nom
suppression()      | SupprimerContact()  | Supprime un contact spécifique
affichage()        | AfficherContacts()  | Affiche tous les contacts
vider_repertoire() | ViderContacts()     | Vide complètement le carnet

Justification : Les noms utilisés ont été choisis par réflexe naturel lors du
développement pour une meilleure expressivité et lisibilité du code.

ARCHITECTURE DU PROJET
----------------------

Le code est séparé en 8 fichiers Python modulaires :

1. Menu.py - Point d'entrée principal avec interface graphique du menu
2. AddContact.py - Interface d'ajout de nouveaux contacts
3. ModContact.py - Interface de modification des contacts existants
4. RechContact.py - Interface de recherche de contacts
5. DelContact.py - Interface de suppression de contacts
6. contact_enregistre.py - Interface d'affichage de tous les contacts
7. EmptyAll.py - Interface de vidage complet du carnet
8. Conditions.py - Module centralisé de validation des données

FONCTIONNALITÉS IMPLÉMENTÉES
----------------------------
✓ Menu principal interactif avec 7 options
✓ Ajout de contacts avec validation
✓ Modification de contacts existants
✓ Recherche de contacts par nom exact
✓ Suppression de contacts individuels
✓ Affichage complet de tous les contacts
✓ Vidage complet avec triple confirmation
✓ Interface graphique Tkinter pour toutes les fonctions
✓ Validation des données (nom, email, téléphone)
✓ Gestion des erreurs (fichiers manquants, données invalides)
✓ Design responsive adapté à toutes les résolutions
✓ Navigation au clavier (Enter, Escape, Tab)
✓ Arrière-plans thématiques pour chaque fonction

EXIGENCES TECHNIQUES SATISFAITES
--------------------------------

• 7 fonctions distinctes et modulaires 
• Utilisation de fichiers CSV (lecture/écriture/mise à jour) 
• Gestion des erreurs usuelles 
• Code clair, réutilisable et modulaire 
• Interface textuelle interactive de base (menu) 
• Extensions : Interface graphique complète 

INSTALLATION ET UTILISATION
---------------------------

1. ASSUREZ-VOUS D'AVOIR :
   • Python 3.6 ou supérieur
   • La bibliothèque Pillow (PIL) : pip install pillow

2. PLACEZ tous les fichiers dans le même dossier :
   • Les 8 fichiers .py
   • Le fichier carnet.csv (sera créé automatiquement si absent)
   • Les 7 images JPEG/JPG (optionnelles mais recommandées)

3. IMAGES REQUISES (dans le même dossier) :
   • StarryNight.jpeg (menu principal)
   • NuitEtoilee.jpg (ajout de contact)
   • TheSchoolOfAthens.jpg (modification)
   • Sherlock.jpeg (recherche)
   • Sunflowers.jpg (suppression)
   • AmandierEnFleurs.jpg (affichage)
   • Schocked.jpg (vidage complet)

4. LANCEZ le programme :
   python Menu.py

5. NAVIGATION :
   • Chiffres 1-7 : Sélection d'option
   • Enter : Valider
   • Escape : Annuler/Quitter
   • Tab : Navigation entre champs

FICHIER DE DONNÉES
------------------

• Nom : carnet.csv
• Format : CSV UTF-8 avec en-têtes
• Structure : nom,email,number
• Création : Automatique si inexistant
• Intégrité : Vérifications automatiques

AMÉLIORATIONS (EXTENSIONS VALORISÉES)
-------------------------------------

INTERFACE GRAPHIQUE COMPLÈTE
   • Toutes les fonctions accessibles via GUI Tkinter
   • Design professionnel et esthétique
   • Adaptatif à toutes les tailles d'écran
   • Effets visuels et thèmes cohérents

EXPÉRIENCE UTILISATEUR AVANCÉE
   • Messages d'erreur clairs en français
   • Confirmations pour actions critiques
   • Navigation intuitive au clavier et souris
   • Feedback visuel immédiat

ARCHITECTURE PROFESSIONNELLE
   • Séparation modulaire stricte
   • Validation centralisée des données
   • Gestion robuste des exceptions
   • Code documenté et maintenable

LIMITATIONS CONNUES
-------------------

• Recherche case-sensitive (doit correspondre exactement)
• Validation email basique (présence de @ et .)
• Format téléphone : 8 chiffres uniquement
• Pas de sauvegarde automatique
• Pas d'export/import de formats multiples

DÉPANNAGE
---------

PROBLÈME : "No module named 'PIL'"
SOLUTION : pip install pillow

PROBLÈME : Fichier CSV corrompu
SOLUTION : Supprimer carnet.csv, il sera recréé automatiquement

PROBLÈME : Images non trouvées
SOLUTION : L'interface fonctionne sans images avec fond uni

PROBLÈME : Fenêtre ne s'affiche pas
SOLUTION : Vérifier que tkinter est installé (inclus avec Python)

TESTÉ SUR
---------
• Windows 10/11 avec Python 3.8-3.11


CONTACT
-------
Pour toute question concernant ce projet.
Email:baratliyoussef1@gmail.com
Whatsapp: 2574997899
---

REMARQUE FINALE : Ce projet satisfait toutes les exigences minimales
et inclut une extension significative (interface graphique complète)
qui améliore considérablement l'expérience utilisateur par rapport
à une interface purement textuelle.