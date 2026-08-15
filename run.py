import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from app import create_app, db
from app.models import Student

#create the app Flask
app = create_app()

#create the database tables if they don't exist
with app.app_context():
    db.create_all()

    #run the app
if __name__ == '__main__':
    app.run(debug=True)
