from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from datetime import datetime
import re

app = Flask(__name__)
app.secret_key = "nexora_services_secret_key_2024"

# Simulación de almacenamiento de mensajes (en producción usarías una base de datos)
mensajes_contacto = []

SERVICIOS = [
    {
        "id": 1,
        "icono": "⚡",
        "titulo": "Consultoría Tecnológica",
        "descripcion": "Transformamos tu negocio con soluciones tecnológicas a medida, optimizando procesos y maximizando la eficiencia operativa.",
        "caracteristicas": ["Análisis de infraestructura", "Hoja de ruta digital", "Implementación ágil"],
    },
    {
        "id": 2,
        "icono": "🛡️",
        "titulo": "Ciberseguridad",
        "descripcion": "Protegemos tus activos digitales con estrategias avanzadas de seguridad, monitoreo continuo y respuesta a incidentes.",
        "caracteristicas": ["Auditoría de seguridad", "Protección 24/7", "Capacitación al equipo"],
    },
    {
        "id": 3,
        "icono": "☁️",
        "titulo": "Servicios en la Nube",
        "descripcion": "Migramos y gestionamos tu infraestructura en la nube con las mejores prácticas del sector para escalar sin límites.",
        "caracteristicas": ["Migración cloud", "Optimización de costos", "Alta disponibilidad"],
    },
    {
        "id": 4,
        "icono": "📊",
        "titulo": "Análisis de Datos",
        "descripcion": "Convertimos tus datos en decisiones estratégicas mediante inteligencia artificial y analítica avanzada.",
        "caracteristicas": ["Business Intelligence", "Machine Learning", "Reportes en tiempo real"],
    },
    {
        "id": 5,
        "icono": "🚀",
        "titulo": "Desarrollo de Software",
        "descripcion": "Creamos aplicaciones web y móviles robustas, escalables y modernas adaptadas a tus necesidades específicas.",
        "caracteristicas": ["Apps web y móvil", "APIs RESTful", "Arquitectura escalable"],
    },
    {
        "id": 6,
        "icono": "🔧",
        "titulo": "Soporte & Mantenimiento",
        "descripcion": "Garantizamos el funcionamiento óptimo de tus sistemas con soporte técnico especializado y mantenimiento preventivo.",
        "caracteristicas": ["Soporte 24/7", "Mantenimiento preventivo", "SLA garantizado"],
    },
]

EQUIPO = [
    {
        "nombre": "Alejandra Vargas",
        "cargo": "CEO & Directora de Estrategia",
        "descripcion": "15 años liderando transformaciones digitales en empresas Fortune 500.",
        "inicial": "AV",
        "color": "from-violet-500 to-purple-600",
    },
    {
        "nombre": "Carlos Mendoza",
        "cargo": "CTO & Arquitecto de Soluciones",
        "descripcion": "Experto en arquitecturas cloud y sistemas distribuidos de alta escala.",
        "inicial": "CM",
        "color": "from-cyan-500 to-blue-600",
    },
    {
        "nombre": "Sofía Herrera",
        "cargo": "Directora de Ciberseguridad",
        "descripcion": "Certificada en CISSP con historial comprobado en protección de infraestructuras críticas.",
        "inicial": "SH",
        "color": "from-emerald-500 to-teal-600",
    },
    {
        "nombre": "Andrés Castillo",
        "cargo": "Líder de Datos & IA",
        "descripcion": "PhD en Ciencias de la Computación, especialista en machine learning aplicado.",
        "inicial": "AC",
        "color": "from-amber-500 to-orange-600",
    },
]

ESTADISTICAS = [
    {"numero": "250+", "etiqueta": "Clientes satisfechos"},
    {"numero": "98%", "etiqueta": "Tasa de retención"},
    {"numero": "15+", "etiqueta": "Años de experiencia"},
    {"numero": "50+", "etiqueta": "Expertos en el equipo"},
]


def validar_email(email):
    patron = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return re.match(patron, email) is not None


def validar_telefono(telefono):
    if not telefono:
        return True
    patron = r"^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}$"
    return re.match(patron, telefono) is not None


@app.route("/")
def index():
    return render_template(
        "index.html",
        servicios=SERVICIOS,
        equipo=EQUIPO,
        estadisticas=ESTADISTICAS,
        año_actual=datetime.now().year,
    )


@app.route("/servicios")
def servicios():
    return render_template(
        "servicios.html",
        servicios=SERVICIOS,
        año_actual=datetime.now().year,
    )


@app.route("/contacto", methods=["GET", "POST"])
def contacto():
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        email = request.form.get("email", "").strip()
        telefono = request.form.get("telefono", "").strip()
        empresa = request.form.get("empresa", "").strip()
        servicio = request.form.get("servicio", "").strip()
        mensaje = request.form.get("mensaje", "").strip()

        errores = []

        if not nombre or len(nombre) < 2:
            errores.append("El nombre debe tener al menos 2 caracteres.")
        if not email or not validar_email(email):
            errores.append("Por favor ingresa un correo electrónico válido.")
        if telefono and not validar_telefono(telefono):
            errores.append("El número de teléfono no tiene un formato válido.")
        if not mensaje or len(mensaje) < 10:
            errores.append("El mensaje debe tener al menos 10 caracteres.")

        if errores:
            for error in errores:
                flash(error, "error")
            return render_template(
                "contacto.html",
                servicios=SERVICIOS,
                año_actual=datetime.now().year,
                form_data=request.form,
            )

        # Guardar el mensaje
        nuevo_mensaje = {
            "id": len(mensajes_contacto) + 1,
            "nombre": nombre,
            "email": email,
            "telefono": telefono or "No proporcionado",
            "empresa": empresa or "No especificada",
            "servicio": servicio or "No especificado",
            "mensaje": mensaje,
            "fecha": datetime.now().strftime("%d/%m/%Y %H:%M"),
        }
        mensajes_contacto.append(nuevo_mensaje)

        flash(
            f"¡Gracias {nombre}! Hemos recibido tu mensaje y te contactaremos pronto.",
            "success",
        )
        return redirect(url_for("contacto"))

    return render_template(
        "contacto.html",
        servicios=SERVICIOS,
        año_actual=datetime.now().year,
        form_data={},
    )


@app.route("/api/mensajes")
def api_mensajes():
    """Endpoint para ver los mensajes recibidos (en producción sería protegido)"""
    return jsonify({"total": len(mensajes_contacto), "mensajes": mensajes_contacto})


@app.errorhandler(404)
def pagina_no_encontrada(e):
    return render_template("404.html", año_actual=datetime.now().year), 404


if __name__ == "__main__":
    app.run(debug=True, port=5000)
