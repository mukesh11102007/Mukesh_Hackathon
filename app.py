from flask import Flask, render_template, request, redirect
from pymongo import MongoClient

app = Flask(__name__)

# MongoDB Connection
client = MongoClient("mongodb+srv://Mukesh:mukesh2198@m.i8bh3sm.mongodb.net/?retryWrites=true&w=majority&appName=M")  # Change to your Atlas URI if using cloud
db = client["university_portal"]
alumni_collection = db["alumni"]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        new_alumni = {
            "name": request.form["name"],
            "year": request.form["year"],
            "department": request.form["department"],
            "location": request.form["location"],
            "email": request.form["email"]
        }
        alumni_collection.insert_one(new_alumni)
        return redirect("/")
    return render_template("register.html")

@app.route("/update", methods=["GET", "POST"])
def update():
    if request.method == "POST":
        email = request.form["email"]
        alumni_collection.update_one(
            {"email": email},
            {"$set": {
                "name": request.form["name"],
                "year": request.form["year"],
                "department": request.form["department"],
                "location": request.form["location"]
            }}
        )
        return redirect("/")
    return render_template("update.html")

@app.route("/search", methods=["GET", "POST"])
def search():
    results = []
    if request.method == "POST":
        query = {}
        year = request.form.get("year")
        dept = request.form.get("department")
        location = request.form.get("location")

        if year:
            query["year"] = year
        if dept:
            query["department"] = dept
        if location:
            query["location"] = location

        results = list(alumni_collection.find(query))
    return render_template("search.html", results=results)

if __name__ == '__main__':
    app.run(debug=True)