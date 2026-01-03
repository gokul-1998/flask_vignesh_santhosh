from flask import Flask


app=Flask(__name__)


@app.route("/")
def hello():
    return "hello"

@app.route("/abc")
def abc():
    return "abcd"

if __name__=="__main__":
    app.run(debug=False)