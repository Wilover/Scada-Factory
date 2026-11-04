from django.urls import path
from .views import *

app_name = "factory"

urlpatterns = [
    path('api/sensordata/create/', SensorDataCreateAPIView.as_view(), name="api-sensordata-create"),
    path('api/sensor/all/', SensorListAPIView.as_view(), name="api-sensor-list"),
    path('api/sensor/data/', SensorLatestDataAPIView.as_view(), name="api-sensor-data"),
    path('home/', HomeView.as_view(), name="home"),
    path('sensor/<int:pk>/', SensorDetailView.as_view(), name="sensor-detail"),
]