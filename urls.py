from django.contrib import admin
from django.urls import path
from securityapp import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("book-guard/", views.book_guard, name="book_guard"),
    path("check-booking/", views.check_booking, name="check_booking"),
    path("admin-login/", views.admin_login, name="admin_login"),
    path("logout/", views.admin_logout, name="admin_logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("guards/", views.guard_list, name="guard_list"),
    path("guards/add/", views.add_guard, name="add_guard"),
    path("bookings/<int:booking_id>/update/", views.update_booking, name="update_booking"),
]
