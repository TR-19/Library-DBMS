from flask import Flask, render_template

app = Flask(__name__)

# Homepage
@app.route('/')
def home():
    return render_template('index.html')

# Books page
@app.route('/books')
def books():
    return render_template('books.html')

# Users page
@app.route('/users')
def users():
    return render_template('users.html')

# Transactions page
@app.route('/transactions')
def transactions():
    return render_template('transactions.html')

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
