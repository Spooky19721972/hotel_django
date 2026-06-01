from django.contrib import admin
from .models import Personnel
from client.models import Client, Chambre, Paiement, Reservation
# Register your models here.
admin.site.register(Personnel)
admin.site.register(Client)
admin.site.register(Chambre)
admin.site.register(Paiement)
admin.site.register(Reservation)
admin.site.site_header = "Hotel Management System"
admin.site.site_title = "Hotel Management System"
admin.site.index_title = "Welcome to the Hotel Management System"