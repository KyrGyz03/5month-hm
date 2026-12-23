from django.contrib import admin
from django.urls import path, include
from product import links

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('product.links'))
]
