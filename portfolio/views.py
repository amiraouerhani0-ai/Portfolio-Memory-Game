from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Projet, InformationPersonnelle, MessageContact

# Page Accueil
def accueil(request):
    projets = Projet.objects.all()[:3]
    info = InformationPersonnelle.objects.first()
    
    return render(request, 'portfolio/accueil.html', {
        'projets': projets,
        'info': info
    })

# Page À propos
def about(request):
    info = InformationPersonnelle.objects.first()
    
    return render(request, 'portfolio/about.html', {
        'info': info
    })

# Page Tous les projets
def projets(request):
    projets = Projet.objects.all()
    info = InformationPersonnelle.objects.first()
    
    return render(request, 'portfolio/projets.html', {
        'projets': projets,
        'info': info
    })

# Page Contact
def contact(request):
    info = InformationPersonnelle.objects.first()
    
    if request.method == 'POST':
        MessageContact.objects.create(
            nom=request.POST.get('nom'),
            email=request.POST.get('email'),
            sujet=request.POST.get('sujet'),
            message=request.POST.get('message')
        )
        messages.success(request, 'Message envoyé avec succès !')
        return redirect('contact')
    
    return render(request, 'portfolio/contact.html', {
        'info': info
    })

# Page Jeu de Mémoire
def memory_game(request):
    info = InformationPersonnelle.objects.first()
    
    return render(request, 'portfolio/memory_game.html', {
        'info': info
    })

