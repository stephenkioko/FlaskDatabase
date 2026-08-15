from flask import Flask
from flask_sqlalchemy import SQLAlchemy

#Initialize database
db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    #secret key for forms and sessions
    app.config['SECRET']='my_secret_key'

    #sqlite database configuration
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    #initialize the database with the app
    db.init_app(app)

    #import the routes
    from app.routes import bp
    app.register_blueprint(bp)
    return app
