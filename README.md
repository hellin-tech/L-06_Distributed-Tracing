# L-06: Distributed Tracing mit Jaeger

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/hellin-tech/L-06_Distributed-Tracing?quickstart=1)

## NovaTech Szenario

Ein Kundenauftrag dauert manchmal 8 Sekunden statt der ueblichen 500ms. Tom und Nina koennen mit Metriken und Logs nicht feststellen, welcher der 7 beteiligten Services den Engpass verursacht. Sie brauchen Distributed Tracing.

## Lernziele

- Jaeger als Tracing-Backend mit Docker aufsetzen
- OpenTelemetry SDK in Python-Services integrieren
- Spans, SpanContext und Trace-Propagation verstehen
- Traces in der Jaeger-UI analysieren und Engpaesse finden

## Aufgaben

1. `aufgaben/docker-compose.yml` — Jaeger All-in-One Setup
2. `aufgaben/tracing_demo.py` — OpenTelemetry Instrumentation (TODOs)
3. `aufgaben/trace_analyse.md` — Traces analysieren und Engpaesse finden

## Starten

```bash
cd aufgaben
docker compose up -d
# Jaeger UI: den weitergeleiteten Port 16686 (Globus-Symbol im VS Code Ports-Panel)
python tracing_demo.py
```
