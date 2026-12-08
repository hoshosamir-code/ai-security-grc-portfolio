import socket
import ssl

def audit_tls_endpoint(hostname):
    context = ssl.create_default_context()
    try:
        with socket.create_connection((hostname, 443), timeout=5) as raw_sock:
            with context.wrap_socket(raw_sock, server_hostname=hostname) as secure_sock:
                cipher_info = secure_sock.cipher()
                tls_version = cipher_info[1]
                return "PASS (" + tls_version + "): " + hostname + " has a valid TLS certificate."
    except ssl.SSLCertVerificationError:
        return "FAIL (Invalid or Expired Certificate): " + hostname
    except Exception:
        return "FAIL (TCP Handshake / Port 443 Closed): " + hostname

targets = ["httpbin.org", "expired.badssl.com", "scanme.nmap.org","api.openai.com"]

with open("week3_tls_audit.txt", "w") as report:
    report.write("WEEK 3 DAY 1: AI ENDPOINT TCP & TLS SECURITY AUDIT\n")
    report.write("==================================================\n")
    for host in targets:
        result = audit_tls_endpoint(host)
        print(result)
        report.write(result + "\n")

print("\nSaved audit evidence to week3_tls_audit.txt")