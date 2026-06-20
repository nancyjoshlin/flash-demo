from flask import Flask, render_template, jsonify

app = Flask(__name__)

users = {
    1: "Nancy",
    2: "John",
    3: "David"
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/health")
def health():
    return jsonify({"status": "UP"})

@app.route("/user/<int:user_id>")
def get_user(user_id):

    if user_id in users:
        return jsonify({
            "status": "VALID USER",
            "user_id": user_id,
            "name": users[user_id]
        })

    return jsonify({
        "status": "INVALID USER",
        "message": "User Not Found"
    }), 404

@app.route("/metrics")
def metrics():
    return jsonify({
        "application": "flask-devops-demo",
        "status": "running",
        "version": "1.0"
    })

if __name__ == "__main__":
    app.run(debug=True)