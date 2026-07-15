# Trace-Analyse: Engpass finden

## Aufgabe 1: Trace verstehen

Nachdem du die tracing_demo.py mit OpenTelemetry instrumentiert hast, oeffne Jaeger UI (http://localhost:16686).

Beantworte folgende Fragen:

1. Wie viele Spans hat ein einzelner process_order Trace?
   > TODO

2. Welcher Span hat die laengste Dauer?
   > TODO

3. Wie ist die Parent-Child-Beziehung der Spans?
   > TODO (Zeichne die Hierarchie)

## Aufgabe 2: Engpass identifizieren

In der Produktion meldet ein Kunde, dass seine Bestellung 8 Sekunden gedauert hat statt 500ms.

Wie wuerdest du in Jaeger vorgehen, um den Engpass zu finden?

1. Schritt 1: TODO
2. Schritt 2: TODO
3. Schritt 3: TODO

## Aufgabe 3: Trace-Log-Korrelation

Erklaere, wie Traces und Logs miteinander verknuepft werden koennen:

- Welches gemeinsame Feld verbindet Trace und Log?
  > TODO

- Wie wuerdest du in der NovaTech-Architektur die Korrelation implementieren?
  > TODO

- Welchen Vorteil bietet die Korrelation bei der Fehlersuche?
  > TODO
