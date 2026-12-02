 port_checker.py
cat << 'EOF' > port_checker.py
import socket

target = "scanme.nmap.org"
ports = [21, 22, 80, 443, 8080]

print(f"Scanning {target}...")

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(2)
    result = s.connect_ex((target, port))
    if result == 0:
        print(f"Port {port}: OPEN")
    else:
        print(f"Port {port}: CLOSED")
    s.close()
EOF
python port_checker.py