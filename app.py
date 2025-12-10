from flask import Flask, render_template, request, url_for, redirect
from flask_socketio import SocketIO
from scanner import perform_scan, validate_target
import threading

app = Flask(__name__)
app.config['SECRET_KEY'] = 's3cr3t_k3y'
socketio = SocketIO(app)

results_cache = {}

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        target = request.form.get('target')
        scan_type = request.form.get('scan_type')
        if validate_target(target):
            return redirect(url_for('terminal', target=target, scan_type=scan_type))
    return render_template('index.html')

@app.route('/terminal')
def terminal():
    return render_template('terminal.html', 
                           target=request.args.get('target'), 
                           scan_type=request.args.get('scan_type'))

@app.route('/report')
def report():
    target = request.args.get('target')
    data = results_cache.get(target)
    if not data: return redirect(url_for('index'))
    return render_template('report.html', target=target, nmap=data['nmap'], nikto=data['nikto'])

@socketio.on('start_scan')
def handle_scan(data):
    target = data['target']
    scan_type = data['scan_type']
    results = perform_scan(target, scan_type, socketio)
    results_cache[target] = results
    socketio.emit('redirect', {'url': url_for('report', target=target)})

if __name__ == '__main__':
    socketio.run(app, debug=True, port=5000)