from django.db import models

class Projet(models.Model):
    titre = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='projets/')
    lien_github = models.URLField(blank=True, null=True)
    lien_demo = models.URLField(blank=True, null=True)
    date_creation = models.DateField(auto_now_add=True)
    technologies = models.CharField(max_length=200)
    
    def __str__(self):
        return self.titre

class InformationPersonnelle(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    titre = models.CharField(max_length=200)
    bio = models.TextField()
    email = models.EmailField()
    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    photo = models.ImageField(upload_to='photos/')
    parcours = models.TextField(blank=True)
    competences = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.prenom} {self.nom}"

class MessageContact(models.Model):
    nom = models.CharField(max_length=100)
    email = models.EmailField()
    sujet = models.CharField(max_length=200)
    message = models.TextField()
    date_envoi = models.DateTimeField(auto_now_add=True)
    lu = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.sujet} - {self.nom}"
