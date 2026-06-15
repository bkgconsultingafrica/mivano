from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),                 # Home page
    path('about/', views.about, name='about'),            # About page
    path('coming_soon/', views.coming_soon, name='coming_soon'), # Testimonials page
    path('our_projects/', views.our_projects, name='our_projects'),               # Blog page
    path('contact/', views.contact, name='contact'),  
    path('submit-contact/', views.contact_form_submission, name='contact_form_submission'),
    path('newsletter/subscribe/', views.subscribe_newsletter, name='subscribe_newsletter'),

]
