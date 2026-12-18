-- Läuft nur beim ersten Start, solange das Datenverzeichnis leer ist.
CREATE TABLE umspannwerke (
    id           SERIAL PRIMARY KEY,
    name         TEXT    NOT NULL,
    ort          TEXT    NOT NULL,
    spannung_kv  INTEGER NOT NULL,
    leistung_mva INTEGER NOT NULL,
    status       TEXT    NOT NULL
);

-- Frei erfundene Demo-Daten
INSERT INTO umspannwerke (name, ort, spannung_kv, leistung_mva, status) VALUES
    ('UW Nordpark',   'Musterstadt', 110,  80, 'in Betrieb'),
    ('UW Hafen',      'Musterstadt', 110, 120, 'in Betrieb'),
    ('UW Talblick',   'Beispielau',  110,  63, 'Wartung'),
    ('UW Westring',   'Demohausen',  380, 300, 'in Betrieb'),
    ('UW Alte Mühle', 'Testdorf',     30,  25, 'ausser Betrieb');
