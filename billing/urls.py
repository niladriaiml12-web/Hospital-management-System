from django.urls import path
from . import views

app_name = "billing"

urlpatterns = [
    path("", views.BillListView.as_view(), name="list"),
    path("add/", views.BillCreateView.as_view(), name="create"),
    path("<int:pk>/", views.BillDetailView.as_view(), name="detail"),
]
