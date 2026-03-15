from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET','POST'])
def index():
    friends = {}
    
    if request.method == 'POST':
        friends["Friend 1"] = request.form['f1']
        friends["Friend 2"] = request.form['f2']
        friends["Friend 3"] = request.form['f3']
        friends["Friend 4"] = request.form['f4']
        friends["Friend 5"] = request.form['f5']

    return render_template('index.html', friends=friends)

if __name__ == '__main__':
    app.run(debug=True)