# 📝 API REST - Administrador de Tareas Personales

API REST completa para gestionar tareas personales, construida con **Flask** y **SQLite**.  
Implementa un CRUD completo siguiendo la estructura básica de un servicio REST.

---

## 📁 Estructura del proyecto

```
api_tareas/
├── app.py            # Código principal de la API
├── test_api.py       # Script de pruebas del CRUD
├── requirements.txt  # Dependencias del proyecto
└── README.md         # Este archivo
```

> La base de datos `tareas.db` se genera automáticamente al correr la app por primera vez.

---

## ⚙️ Instalación y configuración

### 1. Requisitos previos
- Python 3.8 o superior
- pip

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Iniciar el servidor

```bash
python app.py
```

El servidor correrá en: **http://localhost:5000**

---

## 🔌 Endpoints de la API

| Método   | Ruta              | Descripción                        |
|----------|-------------------|------------------------------------|
| `POST`   | `/tareas`         | Crear una nueva tarea              |
| `GET`    | `/tareas`         | Listar todas las tareas            |
| `GET`    | `/tareas/<id>`    | Obtener una tarea por ID           |
| `PUT`    | `/tareas/<id>`    | Actualizar una tarea existente     |
| `DELETE` | `/tareas/<id>`    | Eliminar una tarea                 |

---

## 📦 Modelo de datos

Cada tarea contiene los siguientes campos:

| Campo         | Tipo     | Descripción                                          |
|---------------|----------|------------------------------------------------------|
| `id`          | Integer  | Identificador único (generado automáticamente)       |
| `titulo`      | String   | Título de la tarea (**obligatorio**)                 |
| `descripcion` | Text     | Descripción detallada (**obligatorio**)              |
| `estado`      | String   | Estado actual (**obligatorio**) — ver valores válidos|
| `creada_en`   | DateTime | Fecha y hora de creación                             |
| `actualizada` | DateTime | Fecha y hora de última actualización                 |

### Estados válidos
- `pendiente` *(valor por defecto)*
- `en_progreso`
- `completada`

---

## 🧪 Ejemplos de uso

### ➕ Crear una tarea — `POST /tareas`

```bash
curl -X POST http://localhost:5000/tareas \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Estudiar Flask",
    "descripcion": "Repasar rutas, modelos y SQLAlchemy",
    "estado": "pendiente"
  }'
```

**Respuesta (201 Created):**
```json
{
  "mensaje": "Tarea creada",
  "tarea": {
    "id": 1,
    "titulo": "Estudiar Flask",
    "descripcion": "Repasar rutas, modelos y SQLAlchemy",
    "estado": "pendiente",
    "creada_en": "2026-03-19T10:00:00",
    "actualizada": "2026-03-19T10:00:00"
  }
}
```

---

### 📋 Listar todas las tareas — `GET /tareas`

```bash
curl http://localhost:5000/tareas
```

También puedes **filtrar por estado**:

```bash
curl http://localhost:5000/tareas?estado=pendiente
```

**Respuesta (200 OK):**
```json
{
  "total": 1,
  "tareas": [...]
}
```

---

### 🔍 Obtener una tarea — `GET /tareas/<id>`

```bash
curl http://localhost:5000/tareas/1
```

---

### ✏️ Actualizar una tarea — `PUT /tareas/<id>`

Solo envía los campos que deseas modificar:

```bash
curl -X PUT http://localhost:5000/tareas/1 \
  -H "Content-Type: application/json" \
  -d '{"estado": "completada"}'
```

---

### 🗑️ Eliminar una tarea — `DELETE /tareas/<id>`

```bash
curl -X DELETE http://localhost:5000/tareas/1
```

**Respuesta (200 OK):**
```json
{
  "mensaje": "Tarea 1 eliminada correctamente"
}
```

---

## ⚠️ Códigos de respuesta HTTP

| Código | Significado                              |
|--------|------------------------------------------|
| `200`  | Operación exitosa                        |
| `201`  | Recurso creado exitosamente              |
| `400`  | Error de validación (datos incorrectos)  |
| `404`  | Tarea no encontrada                      |

---

## 🧪 Ejecutar las pruebas

El archivo `test_api.py` prueba todos los endpoints automáticamente:

```bash
python test_api.py
```

Esto ejecuta un CRUD completo incluyendo casos de error y validaciones, usando una base de datos en memoria (no afecta `tareas.db`).

---

## 🛠️ Tecnologías utilizadas

- **[Flask](https://flask.palletsprojects.com/)** — Framework web minimalista para Python
- **[Flask-SQLAlchemy](https://flask-sqlalchemy.palletsprojects.com/)** — ORM para manejar la base de datos
- **[SQLite](https://www.sqlite.org/)** — Base de datos ligera, sin configuración adicional
