from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello World! Your Jenkins 2.579 Pipeline on AWS is working flawlessly!'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
