from flask import Flask
application = Flask(__name__)

@application.route("/")
def home():
    return "<h1>Hello! This is Version 1 of my Web App</h1>"

if __name__ == "__main__":
    application.run()
    