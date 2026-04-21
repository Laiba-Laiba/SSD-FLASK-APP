from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///firstapp.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Database model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    age = db.Column(db.Integer)

    def __repr__(self):
        return f"<User {self.id} {self.first_name}>"

# Home page showing all users
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        # Get form data
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        email = request.form['email']
        age = request.form['age']

        # Add to database
        new_user = User(first_name=first_name, last_name=last_name, email=email, age=int(age))
        db.session.add(new_user)
        db.session.commit()
        return redirect("/")

    users = User.query.all()
    return render_template("index.html", users=users)

# Delete user
@app.route("/delete/<int:id>")
def delete(id):
    user = User.query.get(id)
    if user:
        db.session.delete(user)
        db.session.commit()
    return redirect("/")

# Update user
@app.route("/update/<int:id>", methods=["GET", "POST"])
def update(id):
    user = User.query.get(id)
    if request.method == "POST":
        user.first_name = request.form['first_name']
        user.last_name = request.form['last_name']
        user.email = request.form['email']
        user.age = int(request.form['age'])
        db.session.commit()
        return redirect("/")
    return render_template("update.html", user=user)


if __name__ == "__main__":
    with app.app_context():
        db.create_all()  # Create the database tables
    app.run(debug=True)