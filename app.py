import pandas as pd
from flask import Flask, render_template, request, redirect, url_for, flash, session

app = Flask(__name__)
app.secret_key = 'super_secret_key_shiny'  # Wajib untuk fitur flash & session

# URL CSV Publik untuk Sheet 'user' (gid=1542952786)
USER_SHEET_CSV = "https://docs.google.com/spreadsheets/d/1MmX-SWw-MtTBKwWd6-iml384Y_IBQjIECZOZICgHiGc/export?format=csv&gid=1542952786"

def check_credentials(username, password):
    try:
        # Membaca data sheet user
        df = pd.read_csv(USER_SHEET_CSV)
        
        # Bersihkan nama kolom dan data dari spasi liar
        df.columns = df.columns.str.strip().str.lower()
        df['user'] = df['user'].astype(str).str.strip()
        df['password'] = df['password'].astype(str).str.strip()

        # Pencocokan kredensial
        user_match = df[(df['user'] == username.strip()) & (df['password'] == password.strip())]
        
        return not user_match.empty
    except Exception as e:
        print("Error fetching user data:", e)
        return False

@app.route('/', methods=['GET', 'POST'])
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if check_credentials(username, password):
            session['logged_in'] = True
            session['username'] = username
            return redirect(url_for('dashboard'))
        else:
            flash('Username atau Password salah!', 'danger')
            return redirect(url_for('login'))

    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    return render_template('index.html')

@app.route('/logout')
def logout():
    # Menghapus seluruh data sesi login user
    session.clear()
    flash('Anda telah berhasil logout.', 'info')
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)