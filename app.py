from flask import Flask, render_template
from db import get_connection

app = Flask(__name__)

@app.route('/')
def index():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT Wydziały.Wydział, Kierunki.Kierunek, Przedmioty.Przedmiot from Wydziały join Kierunki on Wydziały.ID=Kierunki.Wydział join Przedmioty on Kierunki.KierunekID=Przedmioty.Kierunek")
    rows = cursor.fetchall()
    przedmioty = [{'Wydział': row.Wydział, 'Kierunek':row.Kierunek, 'Nazwa': row.Przedmiot} for row in rows]
    conn.close()
    return render_template('index.html', przedmioty=przedmioty)

if __name__ == '__main__':
    app.run(debug=True)
