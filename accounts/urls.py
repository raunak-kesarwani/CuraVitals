from django.urls import path
from . import views as v

urlpatterns = [
    # Worker URLs (default)
    path('login/', v.login_view, name='login_view'),
    path('signup/', v.signup_view, name='signup_view'),
    
    # Lab URLs
    path('lab/login/', v.lab_login_view, name='lab_login'),
    path('lab/signup/', v.lab_signup_view, name='lab_signup'),
    
    # Government URLs
    path('government/login/', v.login_view, {'role': 'government'}, name='government_login'),
    
    # Logout URL
    path('logout/', v.logout_view, name='logout_view'),
]