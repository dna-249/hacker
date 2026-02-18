from flask import Flask, render_template, request, redirect,Response
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from num import check

check()
app = Flask(__name__)

# Configure the SQLite database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///orders.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# --- THE MODEL ---
class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    date_ordered = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Order {self.id} by {self.email}>'

# Create the database file
with app.app_context():
    db.create_all()

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        # 1. Get input from the form
        user_email = request.form.get('email')
        user_quantity = request.form.get('quantity')

        # 2. Map input to the Model
        new_order = Order(email=user_email, quantity=user_quantity)

        # 3. Save to the database
        try:
            db.session.add(new_order)
            db.session.commit()
            return render_template('map.html')
        except:
            return "There was an issue saving your order."
    product_data = {"name": "Artisan Spice Honey", "price": "$18.00"}
    return render_template('landing.html', product=product_data)

if __name__ == '__main__':
    app.run(debug=True)