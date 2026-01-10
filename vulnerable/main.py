from flask import Flask, render_template, request, redirect, url_for,session
import sqlite3
import os


BASE_DIR=os.path.dirname(os.path.abspath(__file__))
DB_PATH=os.path.join(BASE_DIR,"initials.db")

def get_db_connection():
    conn=sqlite3.connect(DB_PATH)
    conn.row_factory=sqlite3.Row
    return conn

app=Flask(__name__)
app.secret_key = "dev-secret-key"
@app.route("/",methods=["GET","POST"])
def login():
    if request.method=="POST":
        username = request.form.get("username")
        password = request.form.get("password")
        conn=get_db_connection()
        result=conn.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username,password)
        ).fetchall()
        conn.close()
        if result:
            session["user_id"]=result[0]["id"]
            return redirect(url_for("profile"))
        else:
            return render_template("login.html",error="Invalid username or password")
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
    conn = get_db_connection()
    result_id = conn.execute(
        "SELECT * FROM users WHERE id = ?",
        (id,)
    ).fetchall()
    conn.close()
    if not result_id:
        return "User not found", 404
    return result_id[0]["username"]

@app.route("/admin/users")
def admin():
    conn=get_db_connection()
    all_user=conn.execute("SELECT * FROM users;").fetchall()
    conn.close()
    return render_template("admin.html",users=all_user)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__== "__main__":
    app.run(debug=False)