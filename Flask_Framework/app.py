from flask import Flask

'''It creates an instance of the flask class,
which will be your WSGI (Web Server Gateway Interface) application.'''


app=Flask(__name__)

@app.route("/")##home page
def welcome():
    return "Welcome to this Flask Course."

if __name__=="__main__":
    app.run(debug=True)
# debug=True is used to enable the reload the changes without restarting the server.


