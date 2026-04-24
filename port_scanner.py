import socket

target = input("Enter target IP: ")

print(f"\nScanning target: {target}")
print("Scanning ports 1-10000...\n")

open_ports = []

for port in range(1, 10000):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket.setdefaulttimeout(0.2)

    result = s.connect_ex((target, port))

    if result == 0:
        print(f"Port {port} is OPEN")
        open_ports.append(port)

    s.close()

if not open_ports:
    print("No open ports found.")
else:
    print(f"\nScan finished. Open ports: {open_ports}")