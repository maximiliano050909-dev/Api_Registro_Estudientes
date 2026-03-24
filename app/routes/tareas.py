from flask import Blueprint, jsonify, request
from app import db
from app.models.tarea import Tarea

tareas_bp = Blueprint('tareas', __name__, url_prefix='/tareas')

# ─────── CREATE ───────
@tareas_bp.route("/", methods=["POST"])
def crear_tarea():
    datos = request.get_json()

    if not datos or "titulo" not in datos:
        return jsonify({"error": "El título es obligatorio"}), 400

    nueva = Tarea(
        titulo=datos["titulo"],
        descripcion=datos.get("descripcion", ""),
        estado=datos.get("estado", "pendiente")
    )

    db.session.add(nueva)
    db.session.commit()

    return jsonify(nueva.to_dict()), 201


# ─────── READ ALL ───────
@tareas_bp.route("/", methods=["GET"])
def obtener_tareas():
    tareas = Tarea.query.all()
    return jsonify([t.to_dict() for t in tareas]), 200


# ─────── READ ONE ───────
@tareas_bp.route("/<int:id>", methods=["GET"])
def obtener_tarea(id):
    tarea = Tarea.query.get_or_404(id)
    return jsonify(tarea.to_dict()), 200


# ─────── UPDATE ───────
@tareas_bp.route("/<int:id>", methods=["PUT"])
def actualizar_tarea(id):
    tarea = Tarea.query.get_or_404(id)
    datos = request.get_json()

    if "titulo" in datos:
        tarea.titulo = datos["titulo"]
    if "descripcion" in datos:
        tarea.descripcion = datos["descripcion"]
    if "estado" in datos:
        tarea.estado = datos["estado"]

    db.session.commit()

    return jsonify(tarea.to_dict()), 200


# ─────── DELETE ───────
@tareas_bp.route("/<int:id>", methods=["DELETE"])
def eliminar_tarea(id):
    tarea = Tarea.query.get_or_404(id)

    db.session.delete(tarea)  # eliminación física
    db.session.commit()

    return jsonify({"mensaje": "Tarea eliminada"}), 200