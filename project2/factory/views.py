from django.shortcuts import render
from rest_framework.generics import get_object_or_404
from django.db.models import Avg, Min, Max, F, FloatField, ExpressionWrapper
from django.db.models.functions import Sqrt
from django.views.generic import ListView, DetailView
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import *
from .serializers import *


class SensorDataCreateAPIView(generics.CreateAPIView):
    queryset = SensorData.objects.all()
    serializer_class = SensorDataSerializer1


class HomeView(ListView):
    queryset = ProductionLine.objects.all()
    template_name = 'factory/index.html'


class SensorListAPIView(generics.ListAPIView):
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer2


class SensorDetailView(DetailView):
    model = Sensor

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        sensor = self.get_object()
        data = sensor.data.all()

        aggregates = data.aggregate(
            avg_value=Avg('value'),
            min_value=Min('value'),
            max_value=Max('value'),
        )

        rms_value = data.annotate(
            square=ExpressionWrapper(F('value') * F('value'), output_field=FloatField())
        ).aggregate(rms_value=Sqrt(Avg('square')))['rms_value']

        latest_data = sensor.get_latest_sensor_data()
        latest_value = latest_data.value if latest_data else None
        threshold = sensor.get_active_threshold()
        is_over_threshold = bool(
            latest_value is not None and threshold and latest_value > threshold
        )

        recent_values = list(
            sensor.data.order_by('-timestamp').values_list('value', flat=True)[:100]
        )
        z_score = None
        if latest_value is not None and len(recent_values) > 1:
            mean_value = sum(recent_values) / len(recent_values)
            variance = sum((value - mean_value) ** 2 for value in recent_values) / len(recent_values)
            std_dev = variance ** 0.5
            if std_dev > 0:
                z_score = (latest_value - mean_value) / std_dev

        z_status = 'Недостатньо даних'
        if z_score is not None:
            abs_z = abs(z_score)
            if abs_z <= 2:
                z_status = 'Штатний стан'
            elif abs_z <= 3:
                z_status = 'Попередження'
            else:
                z_status = 'Критична аномалія'

        context.update({
            'avg_value': aggregates['avg_value'],
            'min_value': aggregates['min_value'],
            'max_value': aggregates['max_value'],
            'rms_value': rms_value,
            'latest_value': latest_value,
            'threshold': threshold,
            'is_over_threshold': is_over_threshold,
            'z_score': z_score,
            'z_status': z_status,
        })
        return context


class SensorLatestDataAPIView(APIView):
    def get(self, request):
        sensor_id = request.query_params.get('sensor_id')
        sensor = get_object_or_404(Sensor, id=sensor_id)
        data = list(sensor.data.order_by('-timestamp')[:30])
        data.reverse()

        serializer = SensorDataSerializer2(data, many=True)
        return Response(serializer.data)
