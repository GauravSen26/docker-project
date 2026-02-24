from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/submit", methods=["POST"])
def submit():
    data = request.json
    name = data.get("name")
    email = data.get("email")

    print("Received:", name, email)

    return jsonify({"message": "Data received successfully"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)