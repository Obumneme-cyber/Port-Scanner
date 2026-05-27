# scanner.py — Real Port Scanner
# ----------------------------

import socket

hacker = "invisible"
target = "127.0.0.1"
ports = [21, 22, 80, 443, 8080]

print("=" * 40)
print(f"  {hacker} scanning {target}")
print("=" * 40)

for port in ports:

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    result = sock.connect_ex((target, port))

    if result == 0:
        print(f"\n[OPEN]   Port {port}")
    else:
        print(f"\n[CLOSED] Port {port}")

    sock.close()

print("\n" + "=" * 40)
print(f"Scan done. {len(ports)} ports checked.")
print("=" * 40)
