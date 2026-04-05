import socket

# Common port services
common_ports = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    139: "NetBIOS",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3389: "RDP"
}

def scan_ports(target):
    print(f"\nScanning target: {target}")
    print("==============================")

    for port in range(1, 101):  # keep it fast
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(0.5)

        result = s.connect_ex((target, port))

        if result == 0:
            service = common_ports.get(port, "Unknown")
            print(f"Port {port} ({service}) is OPEN")

        s.close()

    print("\nScan complete.")

if __name__ == "__main__":
    target = input("Enter target (IP or domain): ")
    scan_ports(target)