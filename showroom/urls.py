from django.urls import path
from . import views

urlpatterns = [
    path('',                 views.BranchListView.as_view(),  name='branch-list'),
    path('branch/<int:pk>/', views.BranchDetailView.as_view(), name='branch-detail'),

    path('cars/',                    views.CarListView.as_view(),       name='car-list'),
    path('cars/add/',                views.CarCreateView.as_view(),     name='car-create'),
    path('cars/<int:pk>/edit/',      views.CarUpdateView.as_view(),     name='car-update'),
    path('cars/<int:pk>/delete/',    views.CarDeleteView.as_view(),     name='car-delete'),
    path('cars/<int:pk>/inline-delete/',
                                     views.CarInlineDeleteView.as_view(),
                                     name='car-inline-delete'),
    path('cars/search/',             views.CarSearchView.as_view(),     name='car-search'),

    path('sellers/',                 views.SellerListView.as_view(),    name='seller-list'),
    path('sellers/<int:pk>/',        views.SellerDetailView.as_view(),  name='seller-detail'),
    path('sellers/add/',             views.SellerCreateView.as_view(),  name='seller-create'),
    path('sellers/<int:pk>/edit/',   views.SellerUpdateView.as_view(),  name='seller-update'),
    path('sellers/<int:pk>/delete/', views.SellerDeleteView.as_view(),  name='seller-delete'),
]