from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from events import views as events_views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Autenticação com templates personalizados
    path('login/', auth_views.LoginView.as_view(template_name='events/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # Dashboard protegido
    path('dashboard/', events_views.dashboard, name='dashboard'),

    # Página inicial pública simples
    path('', events_views.home, name='home'),
]
