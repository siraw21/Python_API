from flask import Flask
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)

#Create Database
app.config["SQLALCHEMY_DATABASE_URL"] = "SQLite:///travel.db"

db = SQLAlchemy(app)

class Destination(db.Model):
    id = db.Columns(db.Integer, primary_key=True)
    destination = db.Columns(db.String(50), nullable=False)
    country = db.Columns(db.String(50), nullable=False)
    rating = db.Columns(db.Float, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "destination": self.destination,
            "country": self.country,
            "rating": self.rating
        }
    
with app.app_context():
    db.create_all()    

#Create Routes
@app.route("/")
def home():
    return "Hello"









if __name__== "__main__":
    app.run(debug=True)