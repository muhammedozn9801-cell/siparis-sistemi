from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)

# Sunucudaki tam klasör yolu (KULLANICI_ADIN kısmını PythonAnywhere kullanıcı adınla değiştireceksin)
BASE_DIR = "/home/muhammedaliozenoto/siparis_sistemi"
DB_PATH = os.path.join(BASE_DIR, 'siparisler.db')


def init_db():
    # Klasör yoksa oluşturulmasını garanti edelim
    if not os.path.exists(BASE_DIR):
        os.makedirs(BASE_DIR)

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS siparisler
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  plaka TEXT,
                  model TEXT,
                  parcalar TEXT)''')
    conn.commit()
    conn.close()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/kaydet', methods=['POST'])
def kaydet():
    plaka = request.form['plaka']
    model = request.form['model']
    parcalar = request.form['parcalar']

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO siparisler (plaka, model, parcalar) VALUES (?, ?, ?)", (plaka, model, parcalar))
    conn.commit()
    conn.close()

    return "Talebiniz başarıyla iletildi. Parçalar hazırlanıyor!"


@app.route('/panel')
def panel():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM siparisler ORDER BY id DESC")
    veriler = c.fetchall()
    conn.close()
    return render_template('panel.html', siparisler=veriler)


# Veritabanını baştan oluşturmak için tetikleyelim
init_db()

if __name__ == '__main__':
    app.run(debug=True)