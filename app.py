from flask import Flask, render_template, request, redirect, session, flash, jsonify
from db import get_db
from flask_bcrypt import Bcrypt
import random

app = Flask(__name__)
app.secret_key = "supersecretkey"
bcrypt = Bcrypt(app)

# ---------------- UNIVERSAL ENGINE ----------------
def play_game(bet, mult):
    house_edge = 0.95
    prob = house_edge / mult
    win = random.random() < prob

    if win:
        return "win", bet * mult, prob
    else:
        return "lose", -bet, prob


# ---------------- HOME ----------------
@app.route("/")
def index():
    return render_template("index.html")


# ---------------- REGISTER ----------------
@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        db = get_db()
        cur = db.cursor()

        hashed = bcrypt.generate_password_hash(request.form["password"]).decode()

        try:
            cur.execute(
                "INSERT INTO users(username,password) VALUES(%s,%s)",
                (request.form["username"], hashed)
            )
            db.commit()
            return redirect("/login")
        except:
            flash("Username already exists", "login")

    return render_template("register.html")


# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        db = get_db()
        cur = db.cursor(dictionary=True)

        cur.execute("SELECT * FROM users WHERE username=%s",
                    (request.form["username"],))
        user = cur.fetchone()

        if user and bcrypt.check_password_hash(user["password"], request.form["password"]):
            session["user_id"] = user["id"]
            return redirect("/dashboard")

        flash("Invalid login!", "login")

    return render_template("login.html")


# ---------------- DASHBOARD ----------------
@app.route("/dashboard", methods=["GET","POST"])
def dashboard():
    if "user_id" not in session:
        return redirect("/login")

    db = get_db()
    cur = db.cursor(dictionary=True)

    cur.execute("SELECT * FROM users WHERE id=%s",(session["user_id"],))
    user = cur.fetchone()

    # DEPOSIT
    if "deposit" in request.form:
        amt = float(request.form["amount"])
        if amt > 0:
            cur.execute("UPDATE users SET balance=balance+%s WHERE id=%s",
                        (amt, user["id"]))
            db.commit()
        return redirect("/dashboard")

    # WITHDRAW
    if "withdraw" in request.form:
        amt = float(request.form["withdraw_amount"])
        if 0 < amt <= user["balance"]:
            cur.execute("UPDATE users SET balance=balance-%s WHERE id=%s",
                        (amt, user["id"]))
            db.commit()
        return redirect("/dashboard")

    return render_template("dashboard.html", user=user)


# ---------------- 🎲 DICE AJAX ----------------
@app.route("/play-dice", methods=["POST"])
def play_dice():
    if "user_id" not in session:
        return jsonify({"error":"Login required"})

    data = request.json
    bet = float(data["bet"])
    mult = float(data["mult"])

    db = get_db()
    cur = db.cursor(dictionary=True)

    cur.execute("SELECT * FROM users WHERE id=%s",(session["user_id"],))
    user = cur.fetchone()

    if bet > user["balance"]:
        return jsonify({"error":"Insufficient balance"})

    # 🎯 GAME LOGIC
    result, change, prob = play_game(bet, mult)

    # 🎲 REALISTIC DICE VALUE
    if result == "win":
        dice_value = random.randint(4,6)
    else:
        dice_value = random.randint(1,3)

    # UPDATE BALANCE
    cur.execute("UPDATE users SET balance=balance+%s WHERE id=%s",
                (change, user["id"]))

    db.commit()

    return jsonify({
        "result": result,
        "chance": round(prob*100,1),
        "balance": round(user["balance"] + change,2),
        "dice": dice_value
    })
@app.route('/crash-cashout', methods=['POST'])
def crash_cashout():

    if "user_id" not in session:
        return jsonify({"error": "Login required"})

    data = request.json
    bet = float(data['bet'])
    multiplier = float(data['multiplier'])

    db = get_db()
    cur = db.cursor(dictionary=True)

    # get user
    cur.execute("SELECT * FROM users WHERE id=%s", (session["user_id"],))
    user = cur.fetchone()

    # calculate win
    win_amount = bet * multiplier

    # update balance
    cur.execute(
        "UPDATE users SET balance = balance + %s WHERE id=%s",
        (win_amount, user["id"])
    )

    db.commit()

    return jsonify({
        "balance": round(user["balance"] + win_amount, 2)
    })
@app.route('/crash-lose', methods=['POST'])
def crash_lose():

    if "user_id" not in session:
        return jsonify({"error": "Login required"})

    data = request.json
    bet = float(data['bet'])

    db = get_db()
    cur = db.cursor(dictionary=True)

    # get user
    cur.execute("SELECT * FROM users WHERE id=%s", (session["user_id"],))
    user = cur.fetchone()

    # subtract bet
    cur.execute(
        "UPDATE users SET balance = balance - %s WHERE id=%s",
        (bet, user["id"])
    )

    db.commit()

    return jsonify({
        "balance": round(user["balance"] - bet, 2)
    })
# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)