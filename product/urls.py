from django.urls import path
from .views import ProductCreateView,ProductDetailsView
urlpatterns = [
    path('product/',ProductCreateView.as_view()),
     path('product/<int:pk>/',ProductDetailsView.as_view()),
]
