# ======================================
# IbalIbulKitchen - Flask Website
# ======================================

from flask import Flask, render_template

app = Flask(__name__)

# --- Data Menu ---
PRODUCTS = [
    {
        'id': 1,
        'name': 'Nasi Ayam Geprek',
        'price': 8000,
        'image_url': '/static/img/NasiAyamGeprek.jpg'
    },
    {
        'id': 2,
        'name': 'Ayam Geprek',
        'price': 5000,
        'image_url': '/static/img/AyamGeprek.jpg'
    },
    {
        'id': 3,
        'name': 'Nasi Lele',
        'price': 8000,
        'image_url': '/static/img/NasiLele.jpeg'
    },
    {
        'id': 4,
        'name': 'Nasi Sayap',
        'price': 8000,
        'image_url': '/static/img/NasiSayap.jpeg'
    },
    {
        'id': 5,
        'name': 'Nasi Kepala',
        'price': 8000,
        'image_url': '/static/img/NasiKepala.jpeg'
    },
    {
        'id': 6,
        'name': 'Tahu/Tempe Goreng',
        'price': 1000,
        'image_url': '/static/img/TahuTempe.jpeg'
    },
    {
        'id': 7,
        'name': 'Es Teh / Anget',
        'price': 3000,
        'image_url': '/static/img/EsTehAnget.jpeg'
    },
    {
        'id': 8,
        'name': 'Es Jeruk / Anget',
        'price': 4000,
        'image_url': '/static/img/EsJerukAnget.jpeg'
    },
    {
        'id': 9,
        'name': 'Es Susu / Anget',
        'price': 3500,
        'image_url': '/static/img/EsSusuAnget.jpeg'
    },
    {
        'id': 10,
        'name': 'Es Good Day / Anget',
        'price': 4000,
        'image_url': '/static/img/EsGoodDayAnget.jpeg'
    }
]

# --- Routes (Halaman) ---

@app.route('/')
def home():
    """Halaman Home"""
    return render_template('home.html')

@app.route('/menu')
def menu():
    """Halaman Menu"""
    whatsapp_number = '6288980094145'  # Nomor WA pemilik
    return render_template('menu.html', products=PRODUCTS, whatsapp_number=whatsapp_number)

@app.route('/order')
def order():
    """Halaman Order"""
    whatsapp_number = '6288980094145'
    return render_template('order.html', whatsapp_number=whatsapp_number)

@app.route('/about')
def about():
    """Halaman About Us"""
    return render_template('about.html')

# Jalankan Server
if __name__ == '__main__':
    app.run(debug=True)
