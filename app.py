from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Store assignments temporarily
assignments = []


# Home page
@app.route("/")
def home():
    return render_template("index.html", assignments=assignments)


# Add assignment feature
@app.route("/add", methods=["POST"])
def add_assignment():

    title = request.form.get("title", "").strip()
    due_date = request.form.get("due_date", "").strip()

    # Validate input
    if not title or not due_date:
        return "Assignment title and due date are required", 400

    assignment = {
        "id": len(assignments) + 1,
        "title": title,
        "due_date": due_date,
        "status": "Pending"
    }

    assignments.append(assignment)

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)