import random
import string
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return '<a href="/bilgiler">Rastgele bilgi</a><br><a href="/secret">🔐 Şifre Oluştur</a>'


@app.route("/bilgiler")
def bilgiler():
    bilgi_listesi = [
        "Python, Guido van Rossum tarafından 1991 yılında geliştirilen yüksek seviyeli bir programlama dilidir.",
        "Python çok popülerdir",
        "Flask ile web sitesi yapılabilir"
    ]

    return f"<p>{random.choice(bilgi_listesi)}</p>"


# YENİ SAYFA
@app.route("/secret")
def secret():
    karakterler = string.ascii_letters + string.digits + "!@#$%&*"
    sifre = "".join(random.choice(karakterler) for _ in range(12))

    return f"""
    <h1>🔐 Rastgele Şifre</h1>
    <p>{sifre}</p>
    <a href="/secret">Yeni Şifre Oluştur</a>
    """

app.run(debug=True)
