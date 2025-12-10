import nmap
import subprocess
import re
import time

def validate_target(target):
    pattern = re.compile(
        r"^(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,6}|"
        r"^(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$"
    )
    return pattern.match(target)

def perform_scan(target, scan_type, socketio):
    """
    Orchestrates the scan and emits real-time logs to the WebSocket.
    """
    results = {'nmap': [], 'nikto': None}
    
    # --- PHASE 1: NMAP ---
    socketio.emit('log', {'data': f'[+] Initializing Nmap scan for {target}...'})
    time.sleep(1) # Artificial delay for effect
    
    nm = nmap.PortScanner()
    try:
        socketio.emit('log', {'data': '[*] Scanning top 100 ports...'})
        nm.scan(target, arguments='-sV -T4 --top-ports 100')
        
        hosts = nm.all_hosts()
        if not hosts:
            socketio.emit('log', {'data': '[-] No live hosts found.'})
        else:
            for host in hosts:
                socketio.emit('log', {'data': f'[+] Host found: {host} ({nm[host].state()})'})
                for proto in nm[host].all_protocols():
                    for port in nm[host][proto].keys():
                        service = nm[host][proto][port]
                        log_msg = f"    > Port {port}/tcp open: {service['name']} {service['version']}"
                        socketio.emit('log', {'data': log_msg})
                        
                        # Store result
                        results['nmap'].append({
                            'port': port,
                            'state': service['state'],
                            'name': service['name'],
                            'version': service['version']
                        })
    except Exception as e:
        socketio.emit('log', {'data': f'[!] Nmap Error: {str(e)}'})

    # --- PHASE 2: NIKTO (If Full Scan) ---
    if scan_type == 'full':
        socketio.emit('log', {'data': '----------------------------------------'})
        socketio.emit('log', {'data': '[*] Starting Nikto Web Scanner...'})
        socketio.emit('log', {'data': '[*] This may take up to 60 seconds...'})
        
        try:
            # Streaming Nikto output line by line is hard because it buffers.
            # We will run it, but provide 'heartbeat' updates to the UI.
            command = ['nikto', '-h', target, '-Tuning', '1', '-maxtime', '60']
            process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            
            # Simulate "work" while waiting for process
            while process.poll() is None:
                time.sleep(2)
                socketio.emit('log', {'data': '[.] Nikto analyzing server headers...'})
            
            stdout, stderr = process.communicate()
            results['nikto'] = stdout
            socketio.emit('log', {'data': '[+] Nikto scan completed.'})
            
        except Exception as e:
            socketio.emit('log', {'data': f'[!] Nikto Error: {str(e)}'})

    socketio.emit('log', {'data': '[+] Scan Sequence Finished. Generating Report...'})
    return results