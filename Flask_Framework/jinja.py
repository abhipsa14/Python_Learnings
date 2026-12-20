## Building url dynamically
## Variable rule
## Jinja 2 Template Engine

from flask import Flask,render_template,request

'''It creates an instance of the flask class,
which will be your WSGI (Web Server Gateway Interface) application.'''


app=Flask(__name__)

@app.route("/")##home page
def welcome():
    return "<html><body><h1>Welcome to this Flask Course.</h1></body></html>"

@app.route("/index",methods=["GET"])
def index():
    return render_template('index.html')

@app.route("/about")
def about():
    return render_template('about.html')

@app.route('/submit',methods=["GET","POST"])
def form():
    if request.method=="POST":
        name=request.form.get("name")
        
        return f"<h1>Welcome {name}</h1>"
    return render_template('form.html')

## Variable rule: when we are restricting the type of variable in the url.
# @app.route('/success/<int:score>')
# def success(score):
#     return "The marks you got is " , score

@app.route('/success/<int:score>')
def success(score):
    res=""
    if score>=50:
        res="PASS"
    else:
        res="FAIL"
    return render_template('result.html',result=res)

if __name__=="__main__":
    app.run(debug=True)
# debug=True is used to enable the reload the changes without restarting the server.


