from flask import Flask,render_template,request 

app=Flask(__name__)
@app.route("/")
def home():
    return render_template("home.html")

@app.route("/feedback", methods=["POST","GET"])
def feedback():
    if request.method=="POST":
        name=request.form.get("username")
        messege=request.form.get("messege")
        
        return render_template("thankyou.html",username=name, messege=messege)
    return render_template("feedback.html")
if "__main__"==__name__:
    app.run(debug=True,port=8000)
