from django.urls import path, include


v1_patterns = [
    path('auth/', include(('auth.urls', 'auth'))),
    path('users/', include(('User.urls', 'users'))),
]


urlpatterns = [
    path('v1/', include((v1_patterns, 'v1'))),
]
