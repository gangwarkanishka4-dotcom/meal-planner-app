from flask import Flask, render_template, request, send_file
from recommender import calculate_calories, generate_weekly_plan
import pdf_generator

app = Flask(__name__)

latest_plan = None


@app.route("/", methods=["GET", "POST"])
def home():
    global latest_plan

    if request.method == "POST":

        region = request.form.get("region")
        goal = request.form.get("goal")
        diet = request.form.get("diet")
        weight = float(request.form.get("weight"))
        height = float(request.form.get("height"))

        calories = calculate_calories(weight, goal)

        latest_plan = generate_weekly_plan(region, goal, diet)

        return render_template(
            "index.html",
            result=latest_plan,
            calories=calories
        )

    return render_template("index.html", result=None)


@app.route("/download")
def download():

    if latest_plan is None:
        return "Generate a meal plan first."

    file_path = pdf_generator.create_pdf(latest_plan)

    return send_file(file_path, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)