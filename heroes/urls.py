from django.urls import path,include
from .views import HeroList,HeroDetail




urlpatterns=[
    path("heroes/",HeroList.as_view(),name='hero'),
    path("heroes/<int:pk>/", HeroDetail.as_view())

]