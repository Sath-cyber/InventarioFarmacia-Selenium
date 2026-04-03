from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from datetime import datetime
from functools import wraps

app = Flask(__name__)
app.secret_key = "clave_secreta_inventario"

DATABASE = "inventario.db"

USUARIO = "sathadmin@farmacenter.com"
PASSWORD = "Admin2508*"


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS medicamentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            precio REAL NOT NULL,
            cantidad INTEGER NOT NULL,
            fecha_vencimiento TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def validar_fecha(fecha_texto):
    try:
        datetime.strptime(fecha_texto, "%d/%m/%Y")
        return True
    except ValueError:
        return False


def login_requerido(func):
    @wraps(func)
    def envoltura(*args, **kwargs):
        if "usuario" not in session:
            return redirect(url_for("login"))
        return func(*args, **kwargs)
    return envoltura


@app.after_request
def evitar_cache(response):
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, proxy-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response


@app.route("/", methods=["GET", "POST"])
def login():
    if "usuario" in session:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"].strip()

        if not username and not password:
            return render_template(
                "login.html",
                error="Por favor, complete el formulario"
            )

        if not username:
            return render_template(
                "login.html",
                error="Por favor, inserte su usuario"
            )

        if not password:
            return render_template(
                "login.html",
                error="Por favor, inserte la contraseña"
            )

        if username == USUARIO and password == PASSWORD:
            session["usuario"] = username
            return redirect(url_for("dashboard"))

        return render_template(
            "login.html",
            error="Usuario o contraseña invalido"
        )

    return render_template("login.html", error=None)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/dashboard")
@login_requerido
def dashboard():
    return render_template("dashboard.html")


@app.route("/medicamentos")
@login_requerido
def listar_medicamentos():
    conn = get_db_connection()
    medicamentos = conn.execute("SELECT * FROM medicamentos").fetchall()
    conn.close()
    return render_template("medicamentos.html", medicamentos=medicamentos)


@app.route("/agregar", methods=["GET", "POST"])
@login_requerido
def agregar_medicamento():
    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        precio = request.form["precio"].strip()
        cantidad = request.form["cantidad"].strip()
        fecha_vencimiento = request.form["fecha_vencimiento"].strip()

        if not nombre or not precio or not cantidad or not fecha_vencimiento:
            return render_template(
                "agregar_medicamento.html",
                error="Todos los campos son obligatorios"
            )

        if not validar_fecha(fecha_vencimiento):
            return render_template(
                "agregar_medicamento.html",
                error="La fecha debe estar en formato dd/mm/aaaa"
            )

        try:
            precio = float(precio)
            cantidad = int(cantidad)

            if precio < 0 or cantidad < 0:
                return render_template(
                    "agregar_medicamento.html",
                    error="Precio y cantidad no pueden ser negativos"
                )
        except ValueError:
            return render_template(
                "agregar_medicamento.html",
                error="Precio o cantidad invalido"
            )

        conn = get_db_connection()
        conn.execute("""
            INSERT INTO medicamentos (nombre, precio, cantidad, fecha_vencimiento)
            VALUES (?, ?, ?, ?)
        """, (nombre, precio, cantidad, fecha_vencimiento))
        conn.commit()
        conn.close()

        return redirect(url_for("listar_medicamentos"))

    return render_template("agregar_medicamento.html")


@app.route("/editar/<int:id>", methods=["GET", "POST"])
@login_requerido
def editar_medicamento(id):
    conn = get_db_connection()
    medicamento = conn.execute(
        "SELECT * FROM medicamentos WHERE id = ?",
        (id,)
    ).fetchone()

    if medicamento is None:
        conn.close()
        return "Medicamento no encontrado", 404

    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        precio = request.form["precio"].strip()
        cantidad = request.form["cantidad"].strip()
        fecha_vencimiento = request.form["fecha_vencimiento"].strip()

        if not nombre or not precio or not cantidad or not fecha_vencimiento:
            conn.close()
            return render_template(
                "editar_medicamento.html",
                medicamento=medicamento,
                error="Todos los campos son obligatorios"
            )

        if not validar_fecha(fecha_vencimiento):
            conn.close()
            return render_template(
                "editar_medicamento.html",
                medicamento=medicamento,
                error="La fecha debe estar en formato dd/mm/aaaa"
            )

        try:
            precio = float(precio)
            cantidad = int(cantidad)

            if precio < 0 or cantidad < 0:
                conn.close()
                return render_template(
                    "editar_medicamento.html",
                    medicamento=medicamento,
                    error="Precio y cantidad no pueden ser negativos"
                )
        except ValueError:
            conn.close()
            return render_template(
                "editar_medicamento.html",
                medicamento=medicamento,
                error="Precio o cantidad invalido"
            )

        conn.execute("""
            UPDATE medicamentos
            SET nombre = ?, precio = ?, cantidad = ?, fecha_vencimiento = ?
            WHERE id = ?
        """, (nombre, precio, cantidad, fecha_vencimiento, id))
        conn.commit()
        conn.close()

        return redirect(url_for("listar_medicamentos"))

    conn.close()
    return render_template("editar_medicamento.html", medicamento=medicamento)


@app.route("/eliminar/<int:id>")
@login_requerido
def eliminar_medicamento(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM medicamentos WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("listar_medicamentos"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)