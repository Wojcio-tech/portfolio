from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':

        if request.form.get('button_python'):
            return redirect(url_for('python_skills'))
            
        if request.form.get('button_discord'):
            return redirect(url_for('dc_skills'))
        
        if request.form.get('button_html'):
            return redirect(url_for('html_skills'))
        
        if request.form.get('button_db'):
            return redirect(url_for('data_skills'))

        
        email = request.form.get('email')
        text = request.form.get('text')
        if email and text:
            with open('opinie.txt', 'a', encoding='utf-8') as f:
                f.write(f"{email}: {text}\n")
            return render_template('index.html', feedback_sent=True)

    return render_template('index.html')

@app.route('/python_skills')
def python_skills():
    return render_template('python_skills.html')

@app.route('/html_skills')
def html_skills():
    return render_template('html_skills.html')

@app.route('/dc_skills')
def dc_skills():
    return render_template('dc_skills.html')

@app.route('/data_skills')
def data_skills():
    return render_template('data_skills.html')

if __name__ == "__main__":
    app.run(debug=True)