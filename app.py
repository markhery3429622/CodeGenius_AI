from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
app.static_folder = "static"
app.static_url_path = "/static"
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/check-python", methods=["POST"])
def check_python():
    data = request.get_json(silent=True) or {}
    code = data.get("code", "")
    try:
        compile(code, "<user_code>", "exec")
        return jsonify({"ok": True, "message": "No Python syntax errors found."})
    except SyntaxError as exc:
        return jsonify({
            "ok": False,
            "message": exc.msg,
            "line": exc.lineno,
            "column": exc.offset
        })

@app.route("/api/assistant", methods=["POST"])
def assistant():
    data = request.get_json(silent=True) or {}
    question = data.get("message", "").strip()
    if not question:
        return jsonify({"reply": "Please type a question first."})
    return jsonify({
        "reply": "The AI connection will be added in the next development step. "
                 "For now, your request was received: " + question
    })

if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash
from models import db, User

app = Flask(__name__)

app.static_folder = "static"
app.static_url_path = "/static"

app.config["SECRET_KEY"] = "change-this-secret-key-before-deployment"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///codegenius.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route("/")
def home():
    if "user_id" not in session:
        return redirect(url_for("login"))
    return render_template("index.html")


@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        login_id = request.form.get("login_id", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not login_id or not password:
            flash("Please fill all fields.")
            return redirect(url_for("signup"))

        if len(password) < 8:
            flash("Password must be at least 8 characters.")
            return redirect(url_for("signup"))

        if User.query.filter_by(login_id=login_id).first():
            flash("Account already exists.")
            return redirect(url_for("signup"))

        user = User(name=name, login_id=login_id)
        user.set_password(password)

        db.session.add(user)
        db.session.commit()

        flash("Account created! Please login.")
        return redirect(url_for("login"))

    return render_template("signup.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        login_id = request.form.get("login_id", "").strip().lower()
        password = request.form.get("password", "")

        user = User.query.filter_by(login_id=login_id).first()

        if user and user.check_password(password):
            session.clear()
            session["user_id"] = user.id
            session["user_name"] = user.name
            return redirect(url_for("home"))

        flash("Invalid email/phone or password.")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/api/check-python", methods=["POST"])
def check_python():
    data = request.get_json(silent=True) or {}
    code = data.get("code", "")

    try:
        compile(code, "<user_code>", "exec")
        return jsonify({
            "ok": True,
            "message": "No Python syntax errors found."
        })
    except SyntaxError as exc:
        return jsonify({
            "ok": False,
            "message": exc.msg,
            "line": exc.lineno,
            "column": exc.offset
        })


@app.route("/api/assistant", methods=["POST"])
def assistant():
    data = request.get_json(silent=True) or {}
    question = data.get("message", "").strip()

    if not question:
        return jsonify({"reply": "Please type a question first."})

    return jsonify({
        "reply": "The AI connection will be added in the next development step. "
                 "For now, your request was received: " + question
    })


if __name__ == "__main__":
    app.run(debug=True)
