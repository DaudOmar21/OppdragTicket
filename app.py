from flask import Flask, request, jsonify
import pymysql

app = Flask(__name__)
#app.secret_key = 'Nøkkel'

db_config = {
    'host': 'localhost',
    'user': 'daoma008',
    'passord': 'daauud2008',
    'database': 'ticketsystem'
}

def get_db():
    return pymysql.connect(**db_config)

@app.route('/register', methods=['GET'])
def register():
    conn = get_db()
    cursor = conn.cursor(pymysql.cursors.DictCursors)

    cursor.execute('SELECT * FROM users')
    
    users = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(users)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)