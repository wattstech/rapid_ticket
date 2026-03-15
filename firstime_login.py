from flask import Flask
from ninjaone_caller import ninjaone_caller

def first_time_login():
    app = Flask(__name__)
    ninja = ninjaone_caller()

    app.add_url_rule('/login', 'login', ninja.login)
    app.add_url_rule('/callback', 'callback', ninja.callback)

    if __name__ == "__main__":
        app.run(port=5000)

