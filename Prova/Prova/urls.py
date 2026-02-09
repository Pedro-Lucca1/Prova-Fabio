from django.contrib import admin
from django.urls import path, include
from .views import index

urlpatterns = [
    path('', index, name='index'),
    path('admin/', admin.site.urls),
    path('clientes/', include(('clientes.urls', 'clientes'), namespace='clientes')),
    path('produtos/', include(('produtos.urls', 'produtos'), namespace='produtos')),
]