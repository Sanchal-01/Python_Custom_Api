from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def index():
    return 'Hello !'

# Till this point we have created a simple Flask application with a single route that returns a greeting message when accessed.
# Now we will use API methods to create a custom API that can handle different types of requests and return appropriate responses.

@app.route('/drinks')
def get_drinks():
    # This function is associated with the '/drinks' route and will be executed when a GET request is made to this endpoint.
    # It returns a JSON response containing a list of drinks.
    drinks = ['Coke', 'Pepsi', 'Sprite', 'Fanta']
    return jsonify(drinks)


# The above code defines a route '/drinks' that responds to GET requests by returning a JSON array of drink names.
# The jsonify function is used to convert the Python list into a JSON response.


# Now we need to wrry about the database connection and the data that we want to store in the database.
# For this we will use SQLAlchemy which is an Object Relational Mapper (ORM)
# that allows us to interact with the database using Python objects instead of writing raw SQL queries.


# Now we will create a class called Drink that will represent the drinks table in the database.

# We will do this step and afterwards in the next file 02_application.py we will create the database connection and the data that we want to store in the database.