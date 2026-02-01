import socket
from threading import Thread

print("=== Python Port Scanner ===")

target = input("Enter target IP or domain: ")

# Input validation for ports
while True:
    try:
        start_port = int(input("Start port: "))
        end_port = int(input("End port: "))
        if start_port < 1 or end_port > 65535 or start_port > end_port:
            print("Port range must be between 1 and 65535 and start <= end.")
            continue
        break
    except ValueError:
        print("Ports must be numbers. Try again.")

log = open("scan_results.txt", "w")
print(f"\nScanning {target} from port {start_port} to {end_port}...\n")

def scan_port(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        if s.connect_ex((target, port)) == 0:
            try:
                banner = s.recv(1024).decode().strip()
                output = f"[+] Port {port} OPEN | {banner}"
            except:
                output = f"[+] Port {port} OPEN | No banner"

            print(output)
            log.write(output + "\n")

        s.close()
    except:
        pass

threads = []

for port in range(start_port, end_port + 1):
    t = Thread(target=scan_port, args=(port,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

log.close()
print("\nScan complete. Results saved to scan_results.txt")
