from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return '<h1>Hello, Flask on Linux!</h1>'

if __name__ == '__main__':
    # Setting host to 0.0.0.0 makes it accessible on your local network
    app.run(host='0.0.0.0', port=5000)

