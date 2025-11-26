from flask import Flask, render_template, request, redirect, session, url_for
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'supersecretkey'

def get_lang():
    return session.get('lang', 'ar')

@app.route('/set_lang/<lang>')
def set_lang(lang):
    session['lang'] = lang
    return redirect(request.referrer or url_for('home'))

@app.route('/')
def home():
    lang = get_lang()
    conn = sqlite3.connect('store.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM products LIMIT 10')
    products = cursor.fetchall()
    conn.close()
    texts = {
        'ar': {'title': 'شركة مسار الإتقان', 'welcome': 'مرحبًا بكم في متجر السيارات والدراجات'},
        'en': {'title': 'Masar Al-Itqan Company', 'welcome': 'Welcome to Cars & Bikes Store'}
    }
    return render_template('index.html', products=products, texts=texts[lang], lang=lang)

@app.route('/about')
def about():
    lang = get_lang()
    texts = {
        'ar': {'title': 'من نحن', 'content': 'شركة مسار الإتقان لاستيراد السيارات والدراجات النارية وقطع غيارها.'},
        'en': {'title': 'About Us', 'content': 'Masar Al-Itqan Company for importing cars, motorcycles, and spare parts.'}
    }
    return render_template('about.html', texts=texts[lang], lang=lang)

@app.route('/contact')
def contact():
    lang = get_lang()
    texts = {
        'ar': {'title': 'اتصل بنا', 'content': 'يمكنك التواصل معنا عبر البريد الإلكتروني: info@masar.com'},
        'en': {'title': 'Contact Us', 'content': 'You can contact us via email: info@masar.com'}
    }
    return render_template('contact.html', texts=texts[lang], lang=lang)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=10000)
