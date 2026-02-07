from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient

app = Flask(__name__)

# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")
db = client["studentdb"]
collection = db["students"]

# Home - View Students
@app.route("/")
def index():
    students = collection.find()
    return render_template("index.html", students=students)

# Add Student
@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        student = {
            "id": int(request.form["id"]),
            "name": request.form["name"],
            "age": int(request.form["age"]),
            "email": request.form["email"]
        }
        collection.insert_one(student)
        return redirect(url_for("index"))
    return render_template("add.html")

# Update Student
@app.route("/update/<int:id>", methods=["GET", "POST"])
def update(id):
    student = collection.find_one({"id": id})

    if request.method == "POST":
        collection.update_one(
            {"id": id},
            {"$set": {
                "name": request.form["name"],
                "age": int(request.form["age"]),
                "email": request.form["email"]
            }}
        )
        return redirect(url_for("index"))

    return render_template("update.html", student=student)

# Delete Student
@app.route("/delete/<int:id>")
def delete(id):
    collection.delete_one({"id": id})
    return redirect(url_for("index"))

if __name__ == "__main__":
     app.run(debug=True, use_reloader=False)
