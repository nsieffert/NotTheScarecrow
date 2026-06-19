from flask import Flask, render_template

app = Flask(__name__)
application = app
app.secret_key = 'I am not him' # Required for flash messages@app.route('/')

@app.route('/')
def index():
    return render_template("home.html")


@app.route('/welcome')
def welcome():
    return render_template("welcome.html")
@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/god')
def god():
    return render_template("god.html")

@app.route('/jesus')
def jesus():
    return render_template("jesus.html")

@app.route('/resurrection')
def resurrection():
    return render_template("resurrection.html")

@app.route('/bible')
def bible():
    return render_template("bible.html")

@app.route('/religions')
def religions():
    return render_template("religions.html")

@app.route('/quiz')
def quiz():
    return render_template("quiz.html")


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    app.run(debug=True)



#git: https://github.com/nsieffert/NotTheScarecrow.git
