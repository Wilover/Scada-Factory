from django.db import models

# Create your models here.
class ProductionLine(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


sensor_type_choices = [
    ('t', 'temperature'),
    ('s', 'speed'),
    ('p', 'power'),
    ('h', 'humidity'),
    ('v', 'vibration'),
]

unit_choices = [
    ('t', '°C'),
    ('s', 'm/sec'),
    ('p', 'kW'),
    ('h', '%'),
    ('v', 'mm/sec'),
    ]

class Sensor(models.Model):
    line = models.ForeignKey(
        ProductionLine,
        related_name='sensors',
        on_delete=models.CASCADE,
    )
    name = models.CharField(max_length=50)
    type = models.CharField(max_length=1, choices=sensor_type_choices)
    unit = models.CharField(max_length=1, choices=unit_choices)

    critical_value = models.FloatField(default=0.0)
    alert_threshold = models.FloatField(default=0.0)
    is_critical = models.BooleanField(default=False)

    def __str__(self):
        return self.line.name + ': ' + self.name

    def get_latest_sensor_data(self):
        return self.data.order_by('timestamp').last()

    def get_neighbors_sensor(self):
        return Sensor.objects.filter(line=self.line).exclude(id=self.id)

    def get_active_threshold(self):
        if self.critical_value and self.critical_value > 0:
            return self.critical_value
        return self.alert_threshold

    def update_critical_status(self, latest_value):
        threshold = self.get_active_threshold()
        self.is_critical = bool(threshold and latest_value > threshold)
        self.save(update_fields=['is_critical'])
        return self.is_critical


class SensorData(models.Model):
    sensor = models.ForeignKey(
        Sensor,
        related_name='data',
        on_delete=models.CASCADE,
    )
    value = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['sensor', 'timestamp']),
        ]

    def __str__(self):
        return f'{self.sensor}: {self.value} at {self.timestamp}'