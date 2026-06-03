"""
URL configuration for cat project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from myapp import views
from django.conf import settings
from django.contrib.staticfiles.urls import static
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.urls import reverse


urlpatterns = [
    path("admin/", admin.site.urls),
    path('contact', views.contact, name="contact"),
    path('navbar', views.navbar, name='navbar'),
    path('sample', views.sample),
    path('register',views.register, name='register'),
    path('',views.login, name="login"),
    path('addproduct',views.addproduct),
    path('sidebar',views.sidebar, name='sidebar'),
    path('allproducts', views.allproduct,name="allproducts"),
    path('filterproducts/<str:name>', views.filterproducts,name="filterproducts"),
    path('footer', views.foot),
    path('cart',views.  showaddtocart,name="cart"),
    path("addtocart",views.addtocart,name="addtocart"),
    path('showaddtocart', views.showaddtocart,name='showaddtocart' ),
    path('removefromcart', views.removefromcart),
    path('updatecart/', views.updatecart),
    path('removefromcart/', views.removefromcart),
    path('clearcart/', views.clearcart),
    path('Index', views.Index, name="index"),
    path('checkout/', views.checkout, name="checkout"),
    path('address/', views.save_address, name='address'),
    path('checkout2/', views.checkout2, name="checkout2"),
    path('create_order/', views.create_order, name='create_order'),
    path('save_payment/', views.save_payment, name='save_payment'),
    path('save-address/', views.save_address, name='save_address'),
    path('place-cod-order/', views.place_cod_order, name='place_cod_order'),
    path('Myprofile',views.Myprofile, name='Myprofile'),
    path('successful/', views.payment_success, name='payment_success'),
    path('Editprofile',views.Editprofile, name='Editprofile'),
    path('Changepassword',views.Changepassword, name='Changepassword'),
    path('Forgetyourpassword',views.Forgetyourpassword, name='Forgetyourpassword'),
    






]

urlpatterns+= staticfiles_urlpatterns()
urlpatterns+= static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
