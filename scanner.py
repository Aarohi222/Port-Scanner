import socket
from concurrent.futures import ThreadPoolExecutor

common_ports = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
    53: "DNS", 80: "HTTP", 110: "POP3", 139: "NetBIOS",
    143: "IMAP", 443: "HTTPS", 445: "SMB", 3389: "RDP"
}

def scan_port(target, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)

        result = s.connect_ex((target, port))

        if result == 0:
            service = common_ports.get(port, "Unknown")
            print(f"[OPEN] Port {port} ({service})")

        s.close()
    except:
        pass

def scan_ports(target):
    print(f"\nScanning target: {target}")
    print("=" * 30)

    with ThreadPoolExecutor(max_workers=200) as executor:
        executor.map(lambda port: scan_port(target, port), range(1, 1025))

    print("\nScan complete.")

if __name__ == "__main__":
    target = input("Enter target (IP or domain): ")
    scan_ports(target)