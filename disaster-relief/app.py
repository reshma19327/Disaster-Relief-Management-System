from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Update with your MySQL username, password, and database name
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:root@localhost/disaster_relief'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Models
class Volunteer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(100), nullable=False)

class Donation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Float, nullable=False)
    donor_name = db.Column(db.String(100), nullable=False)
    donor_email = db.Column(db.String(100), nullable=False)

class Disaster(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)

# Initialize the database (run this once to create the tables)
with app.app_context():
    db.create_all()

# Routes
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/volunteer', methods=['POST'])
def volunteer():
    name = request.form['volunteer_name']
    email = request.form['volunteer_email']
    role = request.form['volunteer_role']

    new_volunteer = Volunteer(name=name, email=email, role=role)
    db.session.add(new_volunteer)
    db.session.commit()

    return redirect(url_for('thank_you'))

@app.route('/donate', methods=['POST'])
def donate():
    amount = request.form['amount']
    donor_name = request.form['donor_name']
    donor_email = request.form['donor_email']

    new_donation = Donation(amount=amount, donor_name=donor_name, donor_email=donor_email)
    db.session.add(new_donation)
    db.session.commit()

    return redirect(url_for('thank_you'))

@app.route('/add-disaster', methods=['POST'])
def add_disaster():
    disaster_name = request.form['disasterName']
    disaster_location = request.form['disasterLocation']
    disaster_details = request.form['disasterDetails']

    new_disaster = Disaster(name=disaster_name, location=disaster_location, description=disaster_details)
    db.session.add(new_disaster)
    db.session.commit()

    return redirect(url_for('thank_you'))

@app.route('/thank-you')
def thank_you():
    return "Thank you for your submission!"

if __name__ == "__main__":
    app.run(debug=True)
