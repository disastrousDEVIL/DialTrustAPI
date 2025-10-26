from django.urls import path
from app.api.viewsets.user import CreateUser, LoginUser
from app.api.viewsets.auth import RegisterOrLogin

urlpatterns = [
    path('user/signup', CreateUser.as_view(), name='user-create'),
    path('user/login', LoginUser.as_view(), name='user-login'),
    path('user/register_or_login', RegisterOrLogin.as_view(), name='user-register-login'),
]
