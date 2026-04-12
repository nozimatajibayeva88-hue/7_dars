from .views import home, car_detail, car_by_brands, about, add_book

from django.urls import path


urlpatterns = [
    path('', home, name='home'),
    path('brands/<int:brands_id>/', car_by_brands, name='car_by_brands'),
    path('about', about, name='about'),
    path('car/<int:car_id>/', car_detail, name='car_detail'),
    path('book/add', add_book, name='add_book')

]