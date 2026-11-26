from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Below we have created a database connection using SQLAlchemy.
# The SQLAlchemy class is initialized with the Flask application instance (app) as an argument. 
# This establishes the connection between the Flask application and the database, allowing us to perform database operations using SQLAlchemy's ORM capabilities.


app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///drinks.db'
db = SQLAlchemy(app)


# Below we have created a class called Drink that represents the drinks table in the database.
class Drink(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)
    description = db.Column(db.String(120))

# The below method is used to represent the object of the Drink class in a readable format.
# It returns a string representation of the object, which includes the name and description of the drink.
    def __repr__(self):
        return f"{self.name} - {self.description}"


@app.route('/')
def index():
    return 'Hello !'

@app.route('/drinks')
def get_drinks():
    # This function is associated with the '/drinks' route and will be executed when a GET request is made to this endpoint.
    # It returns a JSON response containing a list of drinks.
    drinks = ['Coke', 'Pepsi', 'Sprite', 'Fanta']
    return jsonify(drinks)