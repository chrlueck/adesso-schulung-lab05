"""Liest Demo-Daten aus PostgreSQL und zeigt sie als HTML-Tabelle."""

import os
import socket

import psycopg
from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <title>{{ titel }}</title>
  <style>
    body { font-family: sans-serif; margin: 0; }
    h1 { background: {{ farbe }}; color: #fff; margin: 0; padding: 1rem 2rem; }
    main { padding: 1rem 2rem; }
    table { border-collapse: collapse; }
    th, td { border-bottom: 1px solid #ccc; padding: .4rem 1rem; text-align: left; }
  </style>
</head>
<body>
  <h1>{{ titel }}</h1>
  <main>
    {% if fehler %}
    <p class="error">Datenbank nicht erreichbar: {{ fehler }}</p>
    {% else %}
    <table>
      <tr>{% for spalte in spalten %}<th>{{ spalte }}</th>{% endfor %}</tr>
      {% for zeile in zeilen %}
      <tr>{% for wert in zeile %}<td>{{ wert }}</td>{% endfor %}</tr>
      {% endfor %}
    </table>
    {% endif %}
    <p>umgebung: {{ umgebung }}</p>
    <p>host: {{ host }}</p>
  </main>
</body>
</html>
"""


def abfrage(statement):
    with psycopg.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        connect_timeout=3,
    ) as conn:
        cursor = conn.execute(statement)
        return [spalte.name for spalte in cursor.description], cursor.fetchall()


@app.get("/")
def index():
    spalten, zeilen, fehler = [], [], None
    try:
        spalten, zeilen = abfrage("SELECT * FROM umspannwerke ORDER BY id")
    except psycopg.Error as exc:
        fehler = str(exc)
    seite = render_template_string(
        PAGE,
        titel=os.environ["TITEL"],
        farbe=os.environ["FARBE"],
        umgebung=os.environ["UMGEBUNG"],
        host=socket.gethostname(),
        spalten=spalten,
        zeilen=zeilen,
        fehler=fehler,
    )
    return seite, 503 if fehler else 200


@app.get("/healthz")
def healthz():
    """Liveness: der Prozess antwortet."""
    return "ok"


@app.get("/readyz")
def readyz():
    """Readiness: die Datenbank antwortet."""
    try:
        abfrage("SELECT 1")
    except psycopg.Error as exc:
        print(f"Datenbank {os.environ['DB_HOST']} nicht erreichbar: {exc}", flush=True)
        return "Datenbank nicht erreichbar", 503
    return "ok"
