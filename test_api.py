"""
Script de prueba — ejecuta el CRUD completo sin necesidad de un servidor HTTP activo.
Usa el cliente de prueba de Flask (no requiere puerto abierto).
"""
import json
from app import app, db

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'  # DB en memoria para tests

with app.app_context():
    db.create_all()

client = app.test_client()

def pretty(label, response):
    data = json.loads(response.data)
    print(f"\n{'='*55}")
    print(f"  {label}  [{response.status_code}]")
    print('='*55)
    print(json.dumps(data, indent=2, ensure_ascii=False))

# ── 1. Crear tareas ──────────────────────────────────────
r = client.post('/tareas', json={
    'titulo': 'Estudiar Flask',
    'descripcion': 'Repasar rutas, modelos y SQLAlchemy',
    'estado': 'pendiente'
})
pretty("POST /tareas  (crear tarea 1)", r)

r = client.post('/tareas', json={
    'titulo': 'Hacer ejercicio',
    'descripcion': 'Correr 30 minutos en el parque',
    'estado': 'en_progreso'
})
pretty("POST /tareas  (crear tarea 2)", r)

r = client.post('/tareas', json={
    'titulo': 'Leer libro de Python',
    'descripcion': 'Capítulos 5 al 8 sobre programación orientada a objetos',
})
pretty("POST /tareas  (crear tarea 3, estado por defecto)", r)

# ── 2. Listar todas ──────────────────────────────────────
r = client.get('/tareas')
pretty("GET /tareas  (todas)", r)

# ── 3. Filtrar por estado ────────────────────────────────
r = client.get('/tareas?estado=pendiente')
pretty("GET /tareas?estado=pendiente", r)

# ── 4. Obtener una por ID ────────────────────────────────
r = client.get('/tareas/1')
pretty("GET /tareas/1", r)

# ── 5. Actualizar ────────────────────────────────────────
r = client.put('/tareas/1', json={'estado': 'completada'})
pretty("PUT /tareas/1  (cambiar estado a completada)", r)

# ── 6. Eliminar ──────────────────────────────────────────
r = client.delete('/tareas/2')
pretty("DELETE /tareas/2", r)

# ── 7. Verificar lista final ─────────────────────────────
r = client.get('/tareas')
pretty("GET /tareas  (lista final)", r)

# ── 8. Errores de validación ─────────────────────────────
r = client.post('/tareas', json={'titulo': 'Sin descripcion'})
pretty("POST /tareas  (error: falta descripcion)", r)

r = client.get('/tareas/999')
pretty("GET /tareas/999  (error: no existe)", r)

r = client.post('/tareas', json={
    'titulo': 'Estado malo',
    'descripcion': 'Prueba',
    'estado': 'inventado'
})
pretty("POST /tareas  (error: estado inválido)", r)

print("\n✅  Todas las pruebas completadas\n")
