from flask import Flask, render_template, request, redirect, url_for,session
import sqlite3
import os
from werkzeug.security import generate_password_hash, check_password_hash
import logging
from datetime import timedelta


BASE_DIR=os.path.dirname(os.path.abspath(__file__))
DB_PATH=os.path.join(BASE_DIR,"initials.db")

logging.basicConfig(
    filename="info.log",
    format="%(asctime)s %(message)s",
    level=logging.WARNING
)

def get_db_connection():
    conn=sqlite3.connect(DB_PATH)
    conn.row_factory=sqlite3.Row
    return conn

app=Flask(__name__)
app.secret_key = "dev-secret-key"

app.permanent_session_lifetime = timedelta(minutes=15)

@app.route("/",methods=["GET","POST"])
def login():
    if request.method=="POST":
        username = request.form.get("username")
        password = request.form.get("password")
        conn=get_db_connection()
        user=conn.execute(
            "SELECT * FROM users WHERE username=?",
            (username,)
        ).fetchone()
        conn.close()
        if user and check_password_hash(user["password"], password):
            session.clear() 
            session.permanent = True
            session["user_id"] = user["id"]
            return redirect(url_for("profile"))
        else:
            ip = request.remote_addr
            logging.warning(f"Failed login attempt for user '{username}' from IP {ip}")
            return render_template("login.html", error="Invalid username or password")
    return render_template("login.html")

@app.route("/profile")
def profile():
        user_id=session.get("user_id")
        if not user_id:
            return redirect(url_for("login"))
        
        conn=get_db_connection()
        user=conn.execute("SELECT * FROM users WHERE id=?",(user_id,)).fetchone()
        conn.close()
        if not user:
            session.clear()
            return redirect(url_for("login"))
        
        return render_template("profile.html",user=user)

@app.route("/user/<int:id>")
def user_profile(id):
    user_id=session.get("user_id")
    if id != session["user_id"]:
        return "Forbidden", 403
    conn = get_db_connection()
    result_id = conn.execute(
        "SELECT * FROM users WHERE id = ?",
        (id,)
    ).fetchone()
    conn.close()
    if not result_id:
        return "User not found",404
    
    return result_id["username"]

def verify_admin():
    user_id=session.get("user_id")
    if not user_id:
        return redirect(url_for("login"))
    
    conn=get_db_connection()
    user=conn.execute("SELECT * FROM users WHERE id=?",(user_id,)).fetchone()
    conn.close()
    if not user or user["role"] != "admin":
        ip = request.remote_addr
        logging.warning(f"Forbidden admin access attempt by user_id={user_id} from IP={ip}")
        return "Access denied",403
    return None


@app.route("/admin/users")
def admin():
    check = verify_admin()
    if check:
        return check

    conn = get_db_connection()
    users = conn.execute("SELECT * FROM users").fetchall()
    conn.close()

    return render_template("admin.html", users=users)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__== "__main__":
    app.run(debug=False)