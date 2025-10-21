import sqlite3

# Crear conexión y base de datos
conn = sqlite3.connect('invitados.db')
cursor = conn.cursor()

# Crear tabla
cursor.execute('''
CREATE TABLE IF NOT EXISTS invitados (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    apellidos TEXT NOT NULL,
    telefono TEXT,
    correo TEXT,
    asistira TEXT CHECK(asistira IN ('Sí', 'No', 'No ha confirmado')),
    acompanantes INTEGER DEFAULT 0
)
''')

conn.commit()
conn.close()

print("✅ Base de datos y tabla 'invitados' creadas correctamente.")
