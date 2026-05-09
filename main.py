from flask import Flask, render_template, request, session
from flask_socketio import SocketIO, emit
import subprocess
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'vibio_ultra_secret_2026'
socketio = SocketIO(app)

# Configuration
ADMIN_PASSWORD = "admin" 
ADMIN_URL = "adminpaneldskodsa"

def search_youtube(query):
    try:
        cmd = ['yt-dlp', f'ytsearch1:{query}', '--dump-json', '--flat-playlist', '--no-playlist']
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        data = json.loads(result.stdout)
        return {
            'title': data.get('title'),
            'thumb': data.get('thumbnails', [{}])[-1].get('url'),
            'id': data.get('id')
        }
    except: return None

@app.route('/')
def index():
    return render_template('index.html')

@app.route(f'/{ADMIN_URL}', methods=['GET', 'POST'])
def admin():
    if request.method == 'POST' and request.form.get('pass') == ADMIN_PASSWORD:
        session['auth'] = True
    if session.get('auth'):
        return render_template('admin.html')
    return '<body style="background:#121212;color:white;display:flex;justify-content:center;padding:50px;"><form method="post"><input type="password" name="pass" placeholder="Password"><button>Enter</button></form></body>'

@socketio.on('submit_request')
def handle_request(data):
    info = search_youtube(data['song'])
    if info:
        info['requester'] = data['name']
        emit('new_request', info, broadcast=True)
        emit('response', {'msg': 'Successfully requested!'}, room=request.sid)

if __name__ == '__main__':
    socketio.run(app, port=5000)