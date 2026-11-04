from django.contrib import admin
from .models import ProductionLine, Sensor, SensorData


@admin.register(ProductionLine)
class ProductionLineAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_active']


@admin.register(Sensor)
class SensorAdmin(admin.ModelAdmin):
    list_display = [
        'id',
        'name',
        'line',
        'type',
        'unit',
        'critical_value',
        'alert_threshold',
        'is_critical',
    ]
    list_filter = ['type', 'unit', 'is_critical']


@admin.register(SensorData)
class SensorDataAdmin(admin.ModelAdmin):
    list_display = ['sensor', 'value', 'timestamp']
    list_filter = ['sensor']
    date_hierarchy = 'timestamp'
