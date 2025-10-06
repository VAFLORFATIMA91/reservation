from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'secret-key'  # Needed for flash messages

# Simulated database (list)
reservations = []

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form['name']
        beach = request.form['beach']
        date = request.form['date']
        people = request.form['people']

        if not name or not beach or not date or not people:
            flash('Please fill out all fields.')
            return redirect(url_for('index'))

        reservation = {
            'name': name,
            'beach': beach,
            'date': date,
            'people': people
        }

        reservations.append(reservation)
        flash('Reservation successful!')
        return redirect(url_for('index'))

    return render_template('index.html', reservations=reservations)

if __name__ == '__main__':
    app.run(debug=True)
