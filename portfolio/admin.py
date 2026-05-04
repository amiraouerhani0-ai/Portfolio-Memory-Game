from django.contrib import admin
from .models import Projet, InformationPersonnelle, MessageContact

admin.site.register(Projet)
admin.site.register(InformationPersonnelle)
admin.site.register(MessageContact)