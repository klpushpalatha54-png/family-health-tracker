from flask import Flask, render_template, request, redirect

app = Flask(__name__)

logs = []
appointments = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/log', methods=['GET', 'POST'])
def log():
    if request.method == 'POST':
        logs.append({
            'name': request.form['name'],
            'walking': request.form['walking'],
            'sleep': request.form['sleep'],
            'water': request.form['water'],
            'date': request.form['date']
        })
        return redirect('/dashboard')
    return render_template('log.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html', logs=logs)

@app.route('/appointments', methods=['GET', 'POST'])
def appointments_page():
    if request.method == 'POST':
        appointments.append({
            'member': request.form['member'],
            'doctor': request.form['doctor'],
            'date': request.form['date'],
            'reason': request.form['reason']
        })
        return redirect('/appointments')
    return render_template('appointments.html', appointments=appointments)

@app.route('/insights')
def insights():
    return render_template('insights.html', logs=logs)

@app.route('/info')
def info():
    return render_template('info.html')

if __name__ == '__main__':
    app.run(debug=True)