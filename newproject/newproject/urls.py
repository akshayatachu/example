"""
URL configuration for newproject project.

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
from newapp import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.description,name="description"),
    path('viewdescription',views.viewdescription,name="viewdescription"),
    path('edit/<int:id>',views.edit,name="edit"),
    path('delete/<int:id>',views.delete,name="delete"),
    path('login',views.login,name="login"),
    path('register',views.register,name="register"),
    path('log_in',views.log_in,name="log_in"),
    path('logout',views.logout,name="logout"),
    path('viewregister',views.viewregister,name="viewregister"),
    path('edit_register/<int:id>',views.edit_register,name="edit_register"),
    path('delete_register/<int:id>',views.delete_register,name="delete_register")
]
  
if settings.DEBUG:
    urlpatterns+=static(settings.MEDIA_URL,
                  document_root=settings.MEDIA_ROOT)
