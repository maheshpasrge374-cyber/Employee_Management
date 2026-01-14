from django.urls import path
from Admin import views

urlpatterns = [
    
    path("",views.Home,name="Home"),
    path("add_emp/",views.add_employee,name="add_emp"),
    path("show_emp/",views.show_employee,name="show_emp"),
    path("delete_emp/<int:pk>/",views.delete_emp,name="delete_emp"),
    path("edit_emp/<int:pk>/",views.edit_emp,name="edit_emp"),
    
    
]
