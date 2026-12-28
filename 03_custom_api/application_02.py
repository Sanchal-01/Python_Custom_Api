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
    drinks = Drink.query.all()
    return jsonify([{'id': drink.id, 'name': drink.name, 'description': drink.description} for drink in drinks])

def create_drink(name, description):
    # This function is used to create a new drink entry in the database.
    # It takes the name and description of the drink as parameters, creates a new Drink object, adds it to the database session, and commits the changes to the database.
    new_drink = Drink(name=name, description=description)
    db.session.add(new_drink)
    db.session.commit()
    return new_drink

def get_drink_by_id(drink_id):
    # This function retrieves a drink from the database based on its ID.
    # It queries the Drink table for a drink with the specified ID and returns the corresponding Drink object if found, or None if not found.
    return Drink.query.get(drink_id)

# Now we want that if user enters the drink name and description in the request body, then we will create a new drink entry in the database.
@app.route('/drinks', methods=['POST'])
def add_drink():
    data = request.get_json()
    name = data.get('name')
    description = data.get('description')
    new_drink = create_drink(name, description)
    return jsonify({'id': new_drink.id, 'name': new_drink.name, 'description': new_drink.description}), 201