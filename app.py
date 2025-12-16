from flask import Flask, Response
from prometheus_client import Counter, Gauge, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Простые метрики без сложных labels
REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP Requests')
UP_METRIC = Gauge('up', 'Whether the service is up')
UP_METRIC.set(1)

@app.route("/")
def hello():
    REQUEST_COUNT.inc()
    return "Привет от Flask-приложения! Всё работает"

@app.route("/metrics")
def metrics():
    REQUEST_COUNT.inc()
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

@app.route("/set_metric/<int:value>")
def set_metric(value):
    """Ручное изменение метрики для демонстрации"""
    if value in [0, 1]:
        UP_METRIC.set(value)
        REQUEST_COUNT.inc()
        return f"Метрика up установлена в {value}"
    return "Используйте 0 или 1", 400

@app.route("/crash")
def crash():
    REQUEST_COUNT.inc()
    raise Exception("Искусственная ошибка для тестирования!")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)