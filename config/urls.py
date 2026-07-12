"""Proyecto URLConf.

Incluye rutas de las apps: security, catalog, customers, invoicing.
"""

from django.contrib import admin
from django.urls import include, path
from core.views import DashboardView
from security.views import InicioTemplate

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", DashboardView.as_view(), name="home"),
    path("dashboard/", DashboardView.as_view(), name="dashboard"),
    path("security/", include("security.urls")),
    path("catalog/", include("catalog.urls")),
  path("customers/", include("customers.urls")),
    path("invoicing/", include("invoicing.urls")),
]

