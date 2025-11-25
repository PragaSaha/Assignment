from flask import Flask, render_template, request
from app.firestore import get_client
from app.tasks import send_welcome_email

app = Flask(__name__)
db = get_client()

@app.route("/", methods=["GET"])
def index():
    return render_template("register.html")

@app.route("/register", methods=["POST"])
def register():
    email = request.form.get("email")
    full_name = request.form.get("fullName")
    password = request.form.get("password")

    if not email or not full_name or not password:
        return "Missing fields", 400

    # Check duplicate
    users_ref = db.collection("users")
    existing = users_ref.where("email", "==", email).stream()
    if any(existing):
        return "Email already registered", 409

    users_ref.add({
        "email": email,
        "fullName": full_name,
        "createdAt": firestore.SERVER_TIMESTAMP,
    })

    # Async email
    send_welcome_email.delay(email, full_name)

    return "Registration successful! Check your email."

if __name__ == "__main__":
    app.run(port=3000)
