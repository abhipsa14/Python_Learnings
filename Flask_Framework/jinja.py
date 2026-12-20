## Building url dynamically
## Variable rule
## Jinja 2 Template Engine

from flask import Flask,render_template,request,redirect,url_for

'''It creates an instance of the flask class,
which will be your WSGI (Web Server Gateway Interface) application.'''


app=Flask(__name__)

@app.route("/")##home page
def welcome():
    return "<html><body><h1>Welcome to this Flask Course.</h1></body></html>"

# @app.route("/index",methods=["GET"])
# def index():
#     return render_template('index.html')

# @app.route("/about")
# def about():
#     return render_template('about.html')

# @app.route('/submit',methods=["GET","POST"])
# def form():
#     if request.method=="POST":
#         name=request.form.get("name")
        
#         return f"<h1>Welcome {name}</h1>"
#     return render_template('form.html')

## Variable rule: when we are restricting the type of variable in the url.
@app.route('/success/<int:score>')
def success(score):
    return f"The marks you got is {score}" 


## example for passing variable in the html page
# @app.route('/success/<int:score>')
# def success(score):
#     res=""
#     if score>=50:
#         res="PASS"
#     else:
#         res="FAIL"
   
#     return render_template('result1.html',result=res)

## Example for conditional statements

# @app.route('/success/<int:score>')
# def success(score):
#     res=""
#     if score>=50:
#         res="PASS"
#     else:
#         res="FAIL"
#     exp={'score':score,'res':res}
#     return render_template('result1.html',result=exp)

# ## IF Condition
# @app.route('/success/<int:score>')
# def success(score):
#     return render_template('result.html',results=score)

# @app.route('/fail/<int:score>')
# def fail(score):
   
#     return render_template('result1.html',result=score)

@app.route('/getresult',methods=["GET","POST"])
def getresult():
    total_Score=0
    if request.method=='POST':
        science=float(request.form.get('Science', 0))
        maths=float(request.form.get('Maths', 0))
        english=float(request.form.get('English', 0))
        total_Score=(science+maths+english)/3
    else:
        return render_template('getresult.html')
    return redirect(url_for('success',score=total_Score))
if __name__=="__main__":
    app.run(debug=True)
# debug=True is used to enable the reload the changes without restarting the server.


