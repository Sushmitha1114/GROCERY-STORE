# app.py
from flask import Flask, render_template, request, redirect, url_for
from models.database import connect_db
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/inventory')
def inventory():
    db = connect_db()
    cursor = db.execute('SELECT * FROM items')
    items = cursor.fetchall()
    db.close()
    return render_template('inventory.html', items=items)

@app.route('/add', methods=['GET', 'POST'])
def add_item():
    if request.method == 'POST':
        name = request.form['name']
        quantity = int(request.form['quantity'])
        price = float(request.form['price'])

        db = connect_db()
        db.execute('INSERT INTO items (name, quantity, price) VALUES (?, ?, ?)', (name, quantity, price))
        db.commit()
        db.close()
        return redirect(url_for('inventory'))

    return render_template('add_item.html')

if __name__ == '__main__':
    app.run(debug=True)
