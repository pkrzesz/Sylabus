from flask import Flask, render_template, jsonify, request
from db import get_connection
from flask_cors import CORS, cross_origin
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager, create_access_token, jwt_required

app = Flask(__name__)
bcrypt = Bcrypt(app)
# app.config["JWT_SECRET_KEY"] = "banan-wszyscy" 
# jwt = JWTManager(app)
CORS(app, resources={r"/*": {"origins": "http://localhost:5173", 'methods':['GET', 'PUT', 'POST']}})

@app.route('/')
@cross_origin()
def index():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT Wydziały.Wydział, Kierunki.Kierunek, Przedmioty.Przedmiot from Wydziały join Kierunki on Wydziały.ID=Kierunki.Wydział join Przedmioty on Kierunki.KierunekID=Przedmioty.Kierunek")
        rows = cursor.fetchall()
        przedmioty = [{'Wydział': row.Wydział, 'Kierunek':row.Kierunek, 'Nazwa': row.Przedmiot} for row in rows]
        conn.close()
        return render_template('index.html', przedmioty=przedmioty)

@app.route('/przedmioty')
@cross_origin()
def get_subjects():
        kierunek = request.args.get('kierunki')
        conn = get_connection()
        cursor = conn.cursor()
        if kierunek != None:
                cursor.execute(f'SELECT * from Przedmioty WHERE Kierunek = {kierunek} ORDER BY Semestr, Przedmiot')
        else:
                cursor.execute("SELECT * from Przedmioty ORDER BY PrzedmiotID")
        rows = cursor.fetchall()
        przedmioty = [{'id': row.PrzedmiotID, 'Kierunek':row.Kierunek, 'Semestr':row.Semestr, 'Nazwa':row.Przedmiot} for row in rows]
        response = jsonify(przedmioty)
        response.headers['Access-Control-Expose-Headers'] = 'X-Total-Count'
        response.headers['X-Total-Count'] = len(przedmioty)
        conn.close()
        return response

@app.get('/przedmioty/<id>')
@cross_origin()
def get_subject(id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(f'SELECT * from Przedmioty where PrzedmiotID = {id}')
        row = cursor.fetchone()
        przedmioty = {'id': row.PrzedmiotID, 'Kierunek':row.Kierunek, 'Semestr':row.Semestr, 'Nazwa': row.Przedmiot}
        conn.close()
        return jsonify(przedmioty)

@app.put('/przedmioty/<id>')
@cross_origin()
def put_subject(id):
        data = request.get_json()
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(f"UPDATE Przedmioty SET Przedmiot = '{data['Nazwa']}', Semestr = '{data['Semestr']}', Kierunek = '{data['Kierunek']}' WHERE PrzedmiotID = {id}")
        cursor.commit()
        conn.close()
        return jsonify(data)

@app.post('/przedmioty')
@cross_origin()
def post_subject():
        data = request.get_json()
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(f"INSERT INTO Przedmioty (Kierunek, Przedmiot, Semestr, Poziom, ECTS, Opis) VALUES ('{data['Kierunek']}', '{data['Nazwa']}', '{data['Semestr']}', '{data['Poziom']}', '{data['ECTS']}', '{data['Opis']}')")
        id = cursor.execute('SELECT SCOPE_IDENTITY()').fetchone()[0]
        cursor.commit()
        conn.close()
        data["id"] = id
        return jsonify(data)

@app.route('/kierunki')
@cross_origin()
def get_courses():
        wydział = request.args.get('wydziały')
        conn = get_connection()
        cursor = conn.cursor()
        if wydział != None:
                cursor.execute(f"SELECT * from Kierunki where Wydział = {wydział}")
        else:
                cursor.execute("SELECT * from Kierunki")
        rows = cursor.fetchall()
        kierunki = [{'id': row.KierunekID, 'Wydział':row.Wydział, 'Nazwa': row.Kierunek} for row in rows]
        response = jsonify(kierunki)
        response.headers['Access-Control-Expose-Headers'] = 'X-Total-Count'
        response.headers['X-Total-Count'] = len(kierunki)
        conn.close()
        return response

@app.get('/kierunki/<id>')
@cross_origin()
def get_course(id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(f'SELECT * from Kierunki where KierunekID = {id}')
        row = cursor.fetchone()
        przedmioty = {'id': row.KierunekID, 'Wydział':row.Wydział, 'Nazwa': row.Kierunek}
        conn.close()
        return jsonify(przedmioty)

@app.route('/wydziały')
@cross_origin()
def get_faculties():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * from Wydziały")
        rows = cursor.fetchall()
        przedmioty = [{'id': row.ID, 'Nazwa': row.Wydział} for row in rows]
        response = jsonify(przedmioty)
        response.headers['Access-Control-Expose-Headers'] = 'X-Total-Count'
        response.headers['X-Total-Count'] = len(przedmioty)
        conn.close()
        return response

@app.get('/wydziały/<id>')
@cross_origin()
def get_faculty(id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(f'SELECT * from Wydziały where ID = {id}')
        row = cursor.fetchone()
        wydziały = {'id': row.ID, 'Wydział':row.Wydział}
        conn.close()
        return jsonify(wydziały)

@app.route('/użytkownicy')
# @jwt_required()
@cross_origin()
def get_people():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * from Użytkownicy')
        rows = cursor.fetchall()
        przedmioty = [{'id': row.id, 'User':row.nazwa, 'Email': row.email} for row in rows]
        response = jsonify(przedmioty)
        response.headers['Access-Control-Expose-Headers'] = 'X-Total-Count'
        response.headers['X-Total-Count'] = len(przedmioty)
        conn.close()
        return response

@app.get('/użytkownicy/<id>')
@cross_origin()
def get_person(id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(f'SELECT * from Użytkownicy WHERE id = {id}')
        row = cursor.fetchone()
        przedmioty = {'id': row.id, 'User':row.nazwa, 'Email': row.email}
        conn.close()
        return jsonify(przedmioty)

@app.put('/użytkownicy/<id>')
@cross_origin()
def put_person(id):
        data = request.get_json()
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(f'SELECT * from Użytkownicy WHERE id = {id}')
        row = cursor.fetchone()
        isValidOld = bcrypt.check_password_hash(row.hasło, data['OldPassword'])
        isValidNew = bcrypt.check_password_hash(row.hasło, data['NewPassword'])
        if isValidOld == True:
                if isValidNew == False:
                        hashed_password = bcrypt.generate_password_hash(data['NewPassword']).decode('utf-8')
                        cursor.execute(f"UPDATE Użytkownicy SET hasło = '{hashed_password}', nazwa = '{data.Użytkownik}', email = '{data.Email}' WHERE id = '{id}'")
                        cursor.commit()
                else:
                        cursor.execute(f"UPDATE Użytkownicy SET nazwa = '{data.Użytkownik}', email = '{data.Email}' WHERE id = '{id}'")
                        cursor.commit()
                conn.close()
                data['id']=id
                return jsonify(data)
        else:
                return jsonify({'Msg': 'Bad password'})

@app.post('/użytkownicy')
# @jwt_required()
@cross_origin()
def post_person():
        data = request.get_json()
        conn = get_connection()
        cursor = conn.cursor()
        hashed_password = bcrypt.generate_password_hash(data['Hasło']).decode('utf-8')
        cursor.execute(f"INSERT INTO Użytkownicy (nazwa, email, hasło, permissions) VALUES ('{data['Użytkownik']}', '{data['Email']}', '{hashed_password}', 'editor')")
        id = cursor.execute('SELECT SCOPE_IDENTITY()').fetchone()[0]
        cursor.commit()
        conn.close()
        data["id"] = id
        return jsonify(data)

@app.route("/login", methods=["POST"])
def login():
        data = request.get_json()
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(f"SELECT * From Użytkownicy where nazwa = '{data['username']}'")
        row = cursor.fetchone()
        isValid = bcrypt.check_password_hash(row.hasło, data['password'])
        if isValid == False:
                return jsonify({'Msg': 'Bad username or password'}), 401
        else:
                return jsonify({'Msg':'Correct'})
                # access_token = create_access_token(identity=data['username'])
                # return jsonify(access_token=access_token)

if __name__ == '__main__':
        app.run(debug=False)
