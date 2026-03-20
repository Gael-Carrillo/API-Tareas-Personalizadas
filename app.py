from flask import Flask, request, jsonify
from database import init_db, get_db_connection
from datetime import datetime

app = Flask(__name__)

with app.app_context():
    init_db()

ESTADOS_VALIDOS = {"pendiente", "en_progreso", "completada"}

def tarea_a_dict(row):
    return {"id": row["id"], "titulo": row["titulo"], "descripcion": row["descripcion"],
            "estado": row["estado"], "creada_en": row["creada_en"], "actualizada_en": row["actualizada_en"]}

@app.route("/tareas", methods=["POST"])
def crear_tarea():
    datos = request.get_json()
    if not datos:
        return jsonify({"error": "Se requiere un cuerpo JSON."}), 400
    titulo = datos.get("titulo", "").strip()
    if not titulo:
        return jsonify({"error": "El campo 'titulo' es obligatorio."}), 400
    descripcion = datos.get("descripcion", "").strip()
    estado = datos.get("estado", "pendiente").strip()
    if estado not in ESTADOS_VALIDOS:
        return jsonify({"error": f"Estado inválido. Usa: {ESTADOS_VALIDOS}"}), 400
    ahora = datetime.utcnow().isoformat()
    conn = get_db_connection()
    cursor = conn.execute(
        "INSERT INTO tareas (titulo, descripcion, estado, creada_en, actualizada_en) VALUES (?,?,?,?,?)",
        (titulo, descripcion, estado, ahora, ahora))
    conn.commit()
    tarea = conn.execute("SELECT * FROM tareas WHERE id=?", (cursor.lastrowid,)).fetchone()
    conn.close()
    return jsonify(tarea_a_dict(tarea)), 201

@app.route("/tareas", methods=["GET"])
def obtener_tareas():
    filtro = request.args.get("estado")
    conn = get_db_connection()
    if filtro:
        filas = conn.execute("SELECT * FROM tareas WHERE estado=? ORDER BY creada_en DESC", (filtro,)).fetchall()
    else:
        filas = conn.execute("SELECT * FROM tareas ORDER BY creada_en DESC").fetchall()
    conn.close()
    return jsonify([tarea_a_dict(f) for f in filas]), 200

@app.route("/tareas/<int:tid>", methods=["GET"])
def obtener_tarea(tid):
    conn = get_db_connection()
    tarea = conn.execute("SELECT * FROM tareas WHERE id=?", (tid,)).fetchone()
    conn.close()
    if not tarea:
        return jsonify({"error": f"Tarea {tid} no encontrada."}), 404
    return jsonify(tarea_a_dict(tarea)), 200

@app.route("/tareas/<int:tid>", methods=["PUT"])
def actualizar_tarea(tid):
    conn = get_db_connection()
    tarea = conn.execute("SELECT * FROM tareas WHERE id=?", (tid,)).fetchone()
    if not tarea:
        conn.close()
        return jsonify({"error": f"Tarea {tid} no encontrada."}), 404
    datos = request.get_json()
    if not datos:
        conn.close()
        return jsonify({"error": "Se requiere un cuerpo JSON."}), 400
    titulo      = datos.get("titulo",      tarea["titulo"]).strip()
    descripcion = datos.get("descripcion", tarea["descripcion"]).strip()
    estado      = datos.get("estado",      tarea["estado"]).strip()
    if not titulo:
        conn.close()
        return jsonify({"error": "'titulo' no puede quedar vacío."}), 400
    if estado not in ESTADOS_VALIDOS:
        conn.close()
        return jsonify({"error": f"Estado inválido. Usa: {ESTADOS_VALIDOS}"}), 400
    ahora = datetime.utcnow().isoformat()
    conn.execute("UPDATE tareas SET titulo=?,descripcion=?,estado=?,actualizada_en=? WHERE id=?",
                 (titulo, descripcion, estado, ahora, tid))
    conn.commit()
    tarea = conn.execute("SELECT * FROM tareas WHERE id=?", (tid,)).fetchone()
    conn.close()
    return jsonify(tarea_a_dict(tarea)), 200

@app.route("/tareas/<int:tid>", methods=["DELETE"])
def eliminar_tarea(tid):
    conn = get_db_connection()
    tarea = conn.execute("SELECT * FROM tareas WHERE id=?", (tid,)).fetchone()
    if not tarea:
        conn.close()
        return jsonify({"error": f"Tarea {tid} no encontrada."}), 404
    conn.execute("DELETE FROM tareas WHERE id=?", (tid,))
    conn.commit()
    conn.close()
    return jsonify({"mensaje": f"Tarea {tid} eliminada correctamente."}), 200

if __name__ == "__main__":
    app.run(debug=True, port=5000)
