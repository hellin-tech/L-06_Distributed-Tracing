"""NovaTech Distributed Tracing - Musterloesung"""

import time
import random
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.jaeger.thrift import JaegerExporter
from opentelemetry.sdk.resources import Resource

resource = Resource.create({"service.name": "novatech-order-service"})
provider = TracerProvider(resource=resource)
jaeger_exporter = JaegerExporter(agent_host_name="localhost", agent_port=6831)
provider.add_span_processor(BatchSpanProcessor(jaeger_exporter))
trace.set_tracer_provider(provider)
tracer = trace.get_tracer("novatech.order")


def validate_order(order_id):
    with tracer.start_as_current_span("validate_order") as span:
        span.set_attribute("order.id", order_id)
        span.set_attribute("validation.type", "full")
        time.sleep(random.uniform(0.05, 0.15))
        span.set_attribute("validation.result", "passed")
        print(f"  Validierung: Auftrag {order_id} geprueft")


def check_inventory(product_id):
    with tracer.start_as_current_span("check_inventory") as span:
        span.set_attribute("product.id", product_id)
        # Simuliere gelegentlichen Engpass
        delay = random.choice([0.1, 0.1, 0.1, 2.5])
        time.sleep(delay)
        available = random.randint(0, 100)
        span.set_attribute("inventory.available", available)
        span.set_attribute("inventory.delay_seconds", delay)
        if delay > 1:
            span.set_attribute("inventory.slow_query", True)
        print(f"  Inventar: Produkt {product_id}, Bestand: {available}")
        return available


def process_payment(order_id, amount):
    with tracer.start_as_current_span("process_payment") as span:
        span.set_attribute("payment.amount", amount)
        span.set_attribute("payment.currency", "EUR")
        span.set_attribute("payment.method", "credit_card")
        time.sleep(random.uniform(0.1, 0.3))
        span.set_attribute("payment.status", "success")
        print(f"  Zahlung: {amount} EUR fuer Auftrag {order_id}")


def send_notification(order_id, customer_email):
    with tracer.start_as_current_span("send_notification") as span:
        span.set_attribute("notification.type", "email")
        span.set_attribute("notification.recipient", customer_email)
        time.sleep(random.uniform(0.03, 0.08))
        span.set_attribute("notification.status", "sent")
        print(f"  Notification: Email an {customer_email}")


def process_order(order_id, customer_email):
    print(f"\nVerarbeite Auftrag: {order_id}")
    with tracer.start_as_current_span("process_order") as span:
        span.set_attribute("order.id", order_id)
        span.set_attribute("customer.email", customer_email)

        validate_order(order_id)
        stock = check_inventory("SENSOR-001")
        process_payment(order_id, 249.99)
        send_notification(order_id, customer_email)

        span.set_attribute("order.status", "completed")
    print(f"Auftrag {order_id} abgeschlossen!")


if __name__ == "__main__":
    print("=== NovaTech Tracing Demo (Musterloesung) ===\n")
    for i in range(3):
        process_order(f"ORD-2024-{i+1:03d}", "kunde@example.com")
    # Flush remaining spans
    provider.force_flush()
    print("\nOeffne http://localhost:16686 um Traces in Jaeger zu sehen")
