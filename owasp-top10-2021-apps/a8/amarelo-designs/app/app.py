
# coding: utf-8

import os
import hmac

from flask import Flask, redirect, render_template, request, session

app = Flask(__name__)

secret_key = os.environ.get("FLASK_SECRET_KEY")
admin_username = os.environ.get("ADMIN_USERNAME")
admin_password = os.environ.get("ADMIN_PASSWORD")

if not secret_key:
    raise RuntimeError("FLASK_SECRET_KEY must be set to a strong, private value")

if not admin_username or not admin_password:
    raise RuntimeError("ADMIN_USERNAME and ADMIN_PASSWORD must be set")

app.config.update(
    SECRET_KEY=secret_key,
    SESSION_COOKIE_NAME="sessionId",
)


@app.route("/")
def ola():
    return render_template('index.html')


@app.route("/admin", methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.values.get('username', '')
        password = request.values.get('password', '')

        valid_username = hmac.compare_digest(username, admin_username)
        valid_password = hmac.compare_digest(password, admin_password)

        if valid_username and valid_password:
            session.clear()
            session.update({"username": username, "admin": True})
            return redirect("/user")

        return redirect("/admin")

    return render_template('admin.html')


@app.route("/user", methods=['GET'])
def userInfo():
    if session.get("admin") is not True:
        return "Não Autorizado!"

    return render_template('user.html')


if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0')
