from rest_framework import serializers
from .models import *

class SensorDataSerializer1(serializers.ModelSerializer):
    value = serializers.FloatField()

    class Meta:
        model = SensorData
        fields = ['sensor', 'value']

    def validate_value(self, value):
        if value < 0:
            raise serializers.ValidationError(
                'Sensor value cannot be negative. Check incoming telemetry data.'
            )
        return value

    def create(self, validated_data):
        sensor_data = super().create(validated_data)
        sensor_data.sensor.update_critical_status(sensor_data.value)
        return sensor_data


class SensorDataSerializer2(serializers.ModelSerializer):
    value = serializers.FloatField()

    class Meta:
        model = SensorData
        fields = ['timestamp', 'value']


class SensorSerializer2(serializers.ModelSerializer):
    get_latest_sensor_data = SensorDataSerializer2(read_only=True)

    class Meta:
        model = Sensor
        fields = [
            'id',
            'name',
            'unit',
            'critical_value',
            'alert_threshold',
            'is_critical',
            'get_latest_sensor_data',
        ]
