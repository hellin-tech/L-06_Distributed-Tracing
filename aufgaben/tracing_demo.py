"""
NovaTech Distributed Tracing Demo
====================================
Simuliert eine Auftragsverarbeitung ueber mehrere Services
mit OpenTelemetry Instrumentation und Jaeger als Backend.

Starte zuerst Jaeger: docker compose up -d
"""

import time
import random

# TODO 1: OpenTelemetry importieren
# from opentelemetry import trace
# from opentelemetry.sdk.trace import TracerProvider
# from opentelemetry.sdk.trace.export import BatchSpanProcessor
# from opentelemetry.exporter.jaeger.thrift import JaegerExporter
# from opentelemetry.sdk.resources import Resource


# TODO 2: Tracer konfigurieren
# resource = Resource.create({"service.name": "novatech-order-service"})
# provider = TracerProvider(resource=resource)
#
# jaeger_exporter = JaegerExporter(
#     agent_host_name="localhost",
#     agent_port=6831,
# )
# provider.add_span_processor(BatchSpanProcessor(jaeger_exporter))
# trace.set_tracer_provider(provider)
# tracer = trace.get_tracer("novatech.order")


def validate_order(order_id):
    """Simuliert Auftragsvalidierung"""
    # TODO 3: Erstelle einen Span "validate_order"
    # with tracer.start_as_current_span("validate_order") as span:
    #     span.set_attribute("order.id", order_id)
    #     span.set_attribute("validation.type", "full")
    #     time.sleep(random.uniform(0.05, 0.15))
    #     span.set_attribute("validation.result", "passed")
    time.sleep(0.1)
    print(f"  Validierung: Auftrag {order_id} geprueft")


def check_inventory(product_id):
    """Simuliert Lagerbestandspruefung"""
    # TODO 4: Erstelle einen Span "check_inventory"
    # Fuege Attribute hinzu: product.id, inventory.available
    # Simuliere gelegentliche Verzoegerung (Engpass)
    time.sleep(0.1)
    available = random.randint(0, 100)
    print(f"  Inventar: Produkt {product_id}, Bestand: {available}")
    return available


def process_payment(order_id, amount):
    """Simuliert Zahlungsverarbeitung"""
    # TODO 5: Erstelle einen Span "process_payment"
    # Fuege Attribute hinzu: payment.amount, payment.currency
    # Simuliere externe API-Latenz
    time.sleep(0.2)
    print(f"  Zahlung: {amount} EUR fuer Auftrag {order_id}")


def send_notification(order_id, customer_email):
    """Simuliert Benachrichtigung"""
    # TODO 6: Erstelle einen Span "send_notification"
    time.sleep(0.05)
    print(f"  Notification: Email an {customer_email}")


def process_order(order_id, customer_email):
    """Hauptfunktion: Auftragsverarbeitung"""
    print(f"\nVerarbeite Auftrag: {order_id}")

    # TODO 7: Erstelle einen Root-Span "process_order"
    # der alle Sub-Spans umschliesst
    # with tracer.start_as_current_span("process_order") as span:
    #     span.set_attribute("order.id", order_id)
    #     span.set_attribute("customer.email", customer_email)

    validate_order(order_id)
    stock = check_inventory("SENSOR-001")
    process_payment(order_id, 249.99)
    send_notification(order_id, customer_email)

    print(f"Auftrag {order_id} abgeschlossen!\n")


if __name__ == "__main__":
    print("=== NovaTech Tracing Demo ===")
    print("Hinweis: Starte Jaeger mit 'docker compose up -d'")
    print("Entkommentiere die TODOs fuer OpenTelemetry-Integration\n")

    for i in range(3):
        process_order(f"ORD-2024-{i+1:03d}", "kunde@example.com")

    print("Oeffne http://localhost:16686 um Traces in Jaeger zu sehen")
