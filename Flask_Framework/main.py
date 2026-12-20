from flask import Flask,render_template

'''It creates an instance of the flask class,
which will be your WSGI (Web Server Gateway Interface) application.'''


app=Flask(__name__)

@app.route("/")##home page
def welcome():
    return "<html><body><h1>Welcome to this Flask Course.</h1></body></html>"

@app.route("/index")
def index():
    return render_template('index.html')

@app.route("/about")
def about():
    return render_template('about.html')
if __name__=="__main__":
    app.run(debug=True)
# debug=True is used to enable the reload the changes without restarting the server.


