from flask import Flask, render_template, request
from quote import calculate_quote, load_pricing

app = Flask(__name__)
pricing_data = load_pricing("pricing.csv")

@app.route("/", methods=["GET", "POST"])
def index():
    quote = None
    if request.method == "POST":
        material = request.form["material"]
        length = float(request.form["length"])
        width = float(request.form["width"])
        quantity = int(request.form["quantity"])
        finish = request.form["finish"]
        project_type = request.form["project_type"]
        complexity = request.form["complexity"]

        quote = calculate_quote(
            material, length, width, quantity,
            finish, project_type, complexity, pricing_data
        )
    return render_template("index.html", quote=quote)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
