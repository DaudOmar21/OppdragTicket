from flask import Flask, request, jsonify, session, redirect
import mariadb


app = Flask(__name__)

db_config = {
    'host': 'localhost',
    'user': 'daoma008',
    'passord': 'daauud2008',
    'database': 'ticketsystem'
}



@app.route('/register', methods=['POST'])
def register():
    if request.method == 'POST':
        brukernavn = request.form.get('brukernavn')
        passord = request.form.get('passord')
        rolle = request.form.get('rolle')

        conn = mariadb.connect(**db_config)
        cursor = conn.cursor()

        cursor.execute(
            f'INSERT INTO users, VALUES (?, ?), ({brukernavn}, {passord})'
        )

        cursor.close()
        conn.close()
        return redirect('/login')



@app.route('/login-user', methods=['POST'])
def loginuser():
    brukernavn = request.form.get('brukernavn')
    passord = request.form.get('passord')

    return redirect('/ticket')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect('/login')
    
    if session['rolle'] == 'drift':
        return redirect('/tickets')
    else:
        return redirect('/ticket')


@app.route('/')
def index():
    return '''
<form method="post" action="/login-user">
<label>Brukernavn</label>
<input type="text" name=brukernavn></input>
<label>Passord</label>
<input type="password" name=passord></input>
<button type="submit"></button>
</form>'''



@app.route('/ticket', methods=['GET', 'POST'])
def ticket():
    if request.method == 'POST':
        tittel = request.form['TICKET']
        beskrivelse = request.form['STATUS']

        conn = mariadb.connect(**db_config)
        cursor = conn.cursor
        cursor.execute(
            f'INSERT INTO ticket, VALUES (?, ?), (bruker_id, {beskrivelse}, {tittel})'
            (session['user_id'], tittel, beskrivelse)
            )
        
        cursor.close()
        conn.close()

@app.route('/registers')
def registers():
    return '''
<form method="POST" action="/registers">
<label>Brukernavn</label>
<input type="text" name=brukernavn></input>
<label>Passord</label>
<input type="password" name=passord></input>
<select name='rolle'>
    <option value= 'bruker'>Bruker</option>
    <option value= 'drift'>Drift-Arbeider</option>
<button type="register"></button>
</form>'''
        

@app.route('/tickets')
def tickets():
    conn = mariadb.connect(**db_config)
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        'SELECT * FROM ticket WHERE bruker_id=%s', (session['user_id'])
    )
    tickets = cursor.fetchall()

    cursor.close()
    conn.close()

app.route('/logout')
def logout():
    session.clear
    return redirect('/login')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)