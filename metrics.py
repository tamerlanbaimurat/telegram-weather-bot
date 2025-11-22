"""
Prometheus metrics for the Telegram Weather Bot
"""
import logging
from datetime import datetime
from prometheus_client import Counter, Gauge, Histogram, start_http_server, Info, CollectorRegistry, REGISTRY
from config import LOG_LEVEL

logger = logging.getLogger(__name__)

# Metrics
weather_requests = Counter(
    'weather_requests_total',
    'Total weather API requests',
    ['status']
)

wardrobe_recommendations = Counter(
    'wardrobe_recommendations_total',
    'Total wardrobe recommendations generated',
    ['model']
)

bot_commands = Counter(
    'bot_commands_total',
    'Total bot commands executed',
    ['command']
)

bot_users = Gauge(
    'bot_active_users',
    'Number of active users'
)

recommendation_latency = Histogram(
    'recommendation_latency_seconds',
    'Time taken to generate recommendations',
    ['model'],
    buckets=(0.5, 1.0, 2.0, 5.0, 10.0)
)

weather_api_latency = Histogram(
    'weather_api_latency_seconds',
    'Time taken to fetch weather data',
    buckets=(0.1, 0.5, 1.0, 2.0, 5.0)
)

errors_total = Counter(
    'bot_errors_total',
    'Total number of errors',
    ['error_type']
)

class UptimeCollector:
    def __init__(self, start_time):
        self._start_time = start_time
    
    def collect(self):
        from prometheus_client.core import GaugeMetricFamily
        uptime = (datetime.now() - self._start_time).total_seconds()
        metric = GaugeMetricFamily(
            'bot_uptime_seconds',
            'Bot uptime in seconds',
            value=uptime
        )
        yield metric


# Tracker for uptime
_bot_start_time = datetime.now()
REGISTRY.register(UptimeCollector(_bot_start_time))


def record_weather_request(status: str):
    """Record weather API request"""
    weather_requests.labels(status=status).inc()


def record_recommendation(model: str):
    """Record recommendation generation"""
    wardrobe_recommendations.labels(model=model).inc()


def record_command(command: str):
    """Record bot command execution"""
    bot_commands.labels(command=command).inc()


def record_error(error_type: str):
    """Record an error"""
    errors_total.labels(error_type=error_type).inc()


def set_active_users(count: int):
    """Set number of active users"""
    bot_users.set(count)


def start_metrics_server(port: int = 8000, addr: str = '0.0.0.0'):
    """Start Prometheus metrics HTTP server"""
    try:
        start_http_server(port, addr=addr)
        logger.info(f"Prometheus metrics server started on {addr}:{port}")
    except Exception as e:
        logger.error(f"Failed to start metrics server: {e}")


def get_metrics_summary() -> dict:
    """Get current metrics summary for /status command"""
    
    return {
        'uptime_seconds': (datetime.now() - _bot_start_time).total_seconds(),
        'weather_requests': int(weather_requests._metrics[('success',)]._value.get()) if weather_requests._metrics else 0,
        'total_recommendations': int(wardrobe_recommendations._value.get()) if hasattr(wardrobe_recommendations, '_value') else 0,
        'total_errors': int(errors_total._value.get()) if hasattr(errors_total, '_value') else 0,
        'active_users': int(bot_users._value.get()) if hasattr(bot_users, '_value') else 0,
    }   

