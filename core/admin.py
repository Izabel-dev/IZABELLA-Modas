from django.contrib import admin

# Registefrom django.contrib import admin
from .models import Produto, Pedido


admin.site.register(Produto)
admin.site.register(Pedido)
