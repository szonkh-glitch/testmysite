from django.urls import path
from .views import CategoryListview, ProductListview, ProductCreateView, ProductDetailView
urlpatterns = [
    path('category/', CategoryListview.as_view(), name='category'),
    path('', ProductListview.as_view(), name='product_list'),
    path('create/', ProductCreateView.as_view(), name='product_create'),
    path('<int:pk>/', ProductDetailView.as_view(), name='product_detail'),
]