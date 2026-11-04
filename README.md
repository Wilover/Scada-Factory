# Scada Factory

A Django application for collecting and monitoring industrial sensor telemetry.
It includes production-line dashboards, threshold alerts, historical charts,
average/minimum/maximum values, RMS, and Z-score analysis.

## Local development

Requires Python 3.10 or newer (validated with Python 3.12).
From the repository root:

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
cd project2
python manage.py migrate
python manage.py loaddata sample_data
python manage.py runserver
```

The sample fixture contains the original archive's production lines, sensors,
and telemetry, without accounts or sessions. Load it into a new development
database; loading it again restores matching sample records by primary key.
The dashboard route is `/factory/home/`. To use Django admin, create your own
account with `python manage.py createsuperuser`.

## Validation

From `project2/` with the virtual environment active:

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test factory
```

## API

- `GET /factory/api/sensor/all/`: list sensors and their latest readings.
- `GET /factory/api/sensor/data/?sensor_id=1`: latest 30 readings, oldest first.
  Unknown, missing, or invalid sensor IDs return HTTP 404.
- `POST /factory/api/sensordata/create/`: send JSON such as
  `{"sensor": 1, "value": 3.5}`. Successful writes return HTTP 201;
  invalid telemetry returns HTTP 400.

Run `python factory/api_online_generation.py` in a second terminal to send
simulated readings once per second. Stop it with Ctrl+C. Known limitation:
the simulator maps sensor 5 to humidity, while the supplied sample database
maps it to speed.

## Project status

The original source was supplied as an archive alongside a Ukrainian thesis.
Frontend charts use Chart.js and styling uses Bootstrap, loaded from
`cdn.jsdelivr.net`. Browser rendering has not been verified in cloud onboarding.

These are prototype development settings, including debug mode and a development
secret key. Configure production security and upgrade the archived Django 5.1.6
baseline before deploying publicly. Generated databases, logs, bytecode, local
virtual environments, and editor backup files are excluded from Git.
