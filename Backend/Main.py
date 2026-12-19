import os
from datetime import timedelta
from flask import Flask, jsonify, render_template, request, session

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "troque-esta-chave-em-producao")
app.permanent_session_lifetime = timedelta(hours=8)

@app.get("/")
def index():
    return render_template("index.html")

@app.post("/api/login")
def login():
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    password = data.get("password") or ""
    if not name or not password:
        return jsonify(message="Preencha Name e Password."), 400

    # Credenciais de demonstração; configure variáveis de ambiente em produção.
    expected_name = os.environ.get("LOGIN_NAME", "pedro")
    expected_password = os.environ.get("LOGIN_PASSWORD", "mude-esta-senha")
    if name == expected_name and password == expected_password:
        session.permanent = True
        session["user_name"] = name
        return jsonify(message="Login realizado com sucesso!", redirect="/bem-vindo")
    return jsonify(message="Name ou Password incorretos."), 401

@app.get("/bem-vindo")
def welcome():
    if "user_name" not in session:
        return "Acesso não autorizado. Faça login primeiro.", 401
    return f"<h1>Bem-vindo, {session['user_name']}!</h1>"

@app.post("/api/logout")
def logout():
    session.clear()
    return jsonify(message="Você saiu da sessão.")

if __name__ == "__main__":
    app.run(debug=True)
