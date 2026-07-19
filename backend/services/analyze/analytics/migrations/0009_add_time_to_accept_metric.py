"""
Django data migration to add the time_to_accept metric:
sum of pickup_time and approval_time (hours from PR creation to final approval).
"""

from django.db import migrations


def add_metric(apps, schema_editor):
    MetricDefinition = apps.get_model('analytics', 'MetricDefinition')

    metric_data = {
        'code': 'time_to_accept',
        'name': 'Time to Accept',
        'description': 'Time (hours) from PR creation to final approval (pickup time + approval time)',
        'category': 'timeseries',
        'default_chart_type': 'bar',
        'supported_chart_types': ['bar'],
        'required_columns': ['pickup_time', 'approval_time'],
        'supports_time_aggregation': False,
        'supports_custom_axes': False,
        'analysis_function': 'time_to_accept',
    }

    if not MetricDefinition.objects.filter(code=metric_data['code']).exists():
        MetricDefinition.objects.create(**metric_data)


def reverse_migration(apps, schema_editor):
    MetricDefinition = apps.get_model('analytics', 'MetricDefinition')
    MetricDefinition.objects.filter(code='time_to_accept').delete()


class Migration(migrations.Migration):

    dependencies = [
        ('analytics', '0008_add_time_review_metrics_and_split_filetypes'),
    ]

    operations = [
        migrations.RunPython(add_metric, reverse_migration),
    ]