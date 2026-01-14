from django.urls import path
from User import views

urlpatterns = [
    path("",views.home),
    path('generate_qr/<str:emp_id>/', views.generate_qr, name='generate_qr'),
    path('attendance/<str:emp_id>/', views.mark_attendance, name='mark_attendance'),
    path("logout/",views.admin_logout,name="admin_logout"),
    path("signup/",views.admin_signup,name="signup"),
    path("login/",views.admin_login,name="login"),

]
