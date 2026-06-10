from django.urls import path
from .import views
urlpatterns=[
    path('',views.hello,name='hello'),
    path('welcome',views.welcome,name='welcome'),
    path('about',views.about,name='about'),
    path('link',views.link,name='link'),
    path('back',views.back,name='back'),
    path('sum',views.sum,name='sum'),
    path('result',views.result,name='result'),

    path('calculator',views.calculator,name='calculator'),
    path('factorial',views.factorial,name='factorial'),
]
