from flask import Flask,render_template

app = Flask(__name__)

@app.route('/')
def hello_world():
    return "Hello World!"

@app.route('/about')
def about():
    return 'This is the about page.'

@app.route('/contact')
def contact():
    return 'This is the contact page.'

@app.route('/name/<name>')
def greet(name):
    return f'Hello,{name}!'

@app.route('/square/<int:number>')
def square(number):
    return f'The square of {number} is {number * number}.'

@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/profile')
def profile():
    return render_template('profile.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)