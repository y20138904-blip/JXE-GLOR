import os
from functools import wraps
from flask import Flask, jsonify, render_template, request, session, redirect, url_for

app = Flask(__name__, template_folder=".")
app.secret_key = os.environ.get('SECRET_KEY', 'change-this-before-deploying')
ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD')

@app.get('/')
def home():
    return redirect(url_for('login'))

@app.get('/login')
def login():
    return render_template('login.html')

@app.get('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.get('/index')
def indexer():
    return render_template('index.html')

@app.get('/admin')
def admin():
    # This starter serves the supplied admin interface. Add server-side
    # authentication before using it with real users or deploying publicly.
    return render_template('admin.html')

@app.get('/health')
def health():
    return jsonify(status='ok', project='JXE GLORY')

@app.post('/api/account/add')
def account_add():
    # No Free Fire login/token protocol or bot engine was supplied.
    # Deliberately do not accept or store account secrets here.
    data = request.get_json(silent=True) or request.form
    uid = str(data.get('uid') or data.get('account_uid') or '').strip()
    if not uid:
        return jsonify(error='Account UID is required'), 400
    return jsonify(
        status='not_configured',
        message='Account linking is not active: connect an authorized, documented API first. Do not submit your guest password/token.'
    ), 501

@app.post('/api/guild/lookup')
def guild_lookup():
    data = request.get_json(silent=True) or request.form
    guild_id = str(data.get('guild_id') or data.get('clan_id') or '').strip()
    if not guild_id:
        return jsonify(error='Guild ID is required'), 400
    return jsonify(
        status='not_configured',
        guild_id=guild_id,
        message='Guild lookup requires an authorized API endpoint; none was supplied.'
    ), 501

if __name__ == '__main__':
    port = int(os.environ.get('PORT', '5000'))
    app.run(host='0.0.0.0', port=port)
