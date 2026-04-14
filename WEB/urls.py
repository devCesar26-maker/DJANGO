from .import views
from django.urls import path
from .views import exportar_pdf

urlpatterns = [
    path('', views.index, name="index"),
    path('dados', views.dados, name='dados'), 
    path('dados/<dado_id>/', views.dado, name='dado'),
    path('new_dado', views.new_dado, name='new_dado'),
    path('new_entry/<dado_id>', views.new_entry, name='new_entry'), 
    path('edit_entry/<entry_id>', views.edit_entry, name='edit_entry'),
    path('deletar/<entry_id>', views.deletar_entrada, name='deletar'),
    path("entries/<int:pk>/pdf/", exportar_pdf, name="exportar_pdf"),
]
    




