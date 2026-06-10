import psycopg
from psycopg_pool import ConnectionPool
from flask import Flask, request, make_response, render_template, redirect

app = Flask(__name__)
dbpool = ConnectionPool()


def get_conn_cm():
    return dbpool.connection()


@app.get("/health")
def health():
    try:
        with get_conn_cm() as conn, conn.cursor() as cur:
            cur.execute("SELECT 1;")

        return {"status": "ok", "db": "ok"}, 200
    except Exception as _:
        return {"status": "error", "db": "down"}, 503


@app.get("/")
def list_view():
    with get_conn_cm() as conn, conn.cursor(row_factory=psycopg.rows.dict_row) as cur:
        cur.execute("SELECT * FROM entries ORDER BY created_at DESC;")
        entries = cur.fetchall()
    return render_template("index.html", entries=entries)


@app.post("/")
def create_view():
    name = request.form.get("name", "").strip()
    message = request.form.get("message", "").strip()
    if not name or not message:
        with get_conn_cm() as conn:
            with conn.cursor(row_factory=psycopg.rows.dict_row) as cur:
                cur.execute("SELECT * FROM entries ORDER BY created_at DESC;")
                entries = cur.fetchall()
        return (
            render_template(
                "index.html",
                entries=entries,
                error="Navn og besked må ikke være tomme.",
            ),
            400,
        )
    with get_conn_cm() as conn, conn.cursor() as cur:
        cur.execute(
            "INSERT INTO entries (name, message) VALUES (%s, %s)", (name, message)
        )
    return redirect("/")


@app.delete("/entry/<int:entry_id>")
def delete_entry(entry_id):
    with get_conn_cm() as conn, conn.cursor() as cur:
        cur.execute("DELETE FROM entries WHERE id = %s", (entry_id,))
    return make_response("", 204)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
