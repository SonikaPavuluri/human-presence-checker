from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/update", methods=["POST"])
def update():
    data = request.json
    print("Received:", data)
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(debug=True)