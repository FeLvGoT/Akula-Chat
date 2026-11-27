
from flask import Flask, send_from_directory, request, jsonify
from flask_socketio import SocketIO
from pathlib import Path
import mariadb
from database import get_db_connection


# Projekta mapes atrasanas vieta
BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

# Izveido Flask lietotni un konfigure SocketIO savienojumu
app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")  #TODO nakotnē nomainīt uz savu domenu, kad būs izlabota kļūda! >_<


# Atver galveno lapu
@app.route("/")
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")


# CSS un JavaScript failu pieejamiba
@app.route("/<path:filename>")
def frontend_files(filename):
    return send_from_directory(FRONTEND_DIR, filename)


# Iegust pedejas 100 zinas no datubazes
@app.route("/api/messages", methods=["GET"])
def get_messages():
    connection = None
    cursor = None

    try:
        # Izveido savienojumu ar datubazi
        connection = get_db_connection()
        cursor = connection.cursor()

        # Atlasa pedejas 100 zinas
        cursor.execute("""
            SELECT id, nickname, message, created_at
            FROM messages
            ORDER BY id DESC
            LIMIT 100
        """)

        rows = cursor.fetchall()

        # Sagatavo datus nosutisanai
        messages = []

        for row in reversed(rows):
            messages.append({
                "id": row[0],
                "nickname": row[1],
                "message": row[2],
                "created_at": row[3].strftime("%Y-%m-%d %H:%M:%S")
            })

        # Nosuta zinas JSON formata
        return jsonify(messages)

    except mariadb.Error as error:
        print("Kluda, iegustot zinas:", error)
        return jsonify({"error": "Neizdevas iegut zinas"}), 500

    finally:
        # Aizver datubazes savienojumu
        if cursor:
            cursor.close()
        if connection:
            connection.close()


# Saglaba jaunu zinu datubaze
@app.route("/api/messages", methods=["POST"])
def send_message():
    connection = None
    cursor = None

    try:
        # Iegust datus no pieprasijuma
        data = request.get_json()

        if not data:
            return jsonify({"error": "Nav ievaditi dati"}), 400

        # Iegust niku un zinas tekstu
        nickname = (data.get("nickname") or "").strip()
        message = (data.get("message") or "").strip()

        # Parbauda ievaditos datus
        if not nickname or not message:
            return jsonify({"error": "Aizpildi visus laukus"}), 400

        # Parbauda teksta garumu
        if len(nickname) > 20 or len(message) > 1000:
            return jsonify({"error": "Teksts ir par garu"}), 400

        # Izveido savienojumu ar datubazi
        connection = get_db_connection()
        cursor = connection.cursor()

        # Saglaba jauno zinu datubaze
        cursor.execute(
            "INSERT INTO messages (nickname, message) VALUES (?, ?)",
            (nickname, message)
        )

        # Apstiprina izmainas datubaze
        connection.commit()

        # Nosuta jauno zinu visiem pieslegtajiem lietotajiem
        socketio.emit("new_message", {
            "id": cursor.lastrowid,
            "nickname": nickname,
            "message": message
        })

        # Atgriez nosutitas zinas datus
        return jsonify({
            "success": True,
            "id": cursor.lastrowid,
            "nickname": nickname,
            "message": message
        }), 201

    except mariadb.Error as error:
        print("Kluda, saglabajot zinu:", error)
        return jsonify({"error": "Neizdevas saglabat zinu"}), 500

    finally:
        # Aizver datubazes savienojumu
        if cursor:
            cursor.close()
        if connection:
            connection.close()


# Palaiz Flask serveri
if __name__ == "__main__":
    print("Akula Chat serveris ir palaists!")
    socketio.run(app,host="127.0.0.1",port=8000,allow_unsafe_werkzeug=True)
