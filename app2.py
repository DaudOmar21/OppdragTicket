from flask import Flask, request, jsonify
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

        conn = mariadb.connect(**db_config)
        cursor = conn.cursor()

        cursor.execute(
            f'INSERT INTO users, VALUES (?, ?), ({brukernavn}, {passord})'
        )

        cursor.close()
        conn.close()



@app.route('/login-user', methods=['POST'])
def loginuser():
    brukernavn = request.form.get('brukernavn')
    passord = request.form.get('passord')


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

@app.route('./ticket', methods=['GET', 'POST'])
def ticket():
    if request.method == 'POST':
        tittel = request.form['TICKET']
        beskrivelse = request.form['STATUS']

        conn = mariadb.connect(**db_config)
        cursor = conn.cursor
        cursor.execute(
            f'INSERT INTO ticket, VALUES (?, ?), (bruker_id, {beskrivelse}, {tittel})' 
            )
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)