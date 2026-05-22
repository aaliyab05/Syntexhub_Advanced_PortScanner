import socket
import threading
from queue import Queue
from datetime import datetime
from colorama import Fore, init

# Initialize colorama
init()

# Queue for ports
queue = Queue()

# Open logs file
log_file = open("logs.txt", "a")

print(Fore.CYAN + "=" * 60)
print(Fore.YELLOW + "        ADVANCED TCP PORT SCANNER")
print(Fore.CYAN + "=" * 60)

# Target input
target = input(Fore.GREEN + "Enter Target Website/IP: ")

# Port Range
start_port = int(input(Fore.GREEN + "Enter Start Port: "))
end_port = int(input(Fore.GREEN + "Enter End Port: "))

# Convert hostname to IP
try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print(Fore.RED + "Hostname could not be resolved.")
    exit()

print(Fore.CYAN + f"\nScanning Target: {target_ip}")
print(Fore.CYAN + f"Time Started: {datetime.now()}\n")

# Scan Function
def scan_port(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(1)

        result = s.connect_ex((target_ip, port))

        if result == 0:
            print(Fore.GREEN + f"[OPEN] Port {port}")

            # Banner grabbing
            try:
                banner = s.recv(1024).decode().strip()
                print(Fore.MAGENTA + f"Banner: {banner}")
            except:
                banner = "No Banner"

            # Save log
            log_file.write(f"OPEN Port: {port} | Banner: {banner}\n")

        s.close()

    except:
        pass

# Thread Worker
def threader():
    while True:
        worker = queue.get()
        scan_port(worker)
        queue.task_done()

# Create Threads
for x in range(100):
    t = threading.Thread(target=threader)
    t.daemon = True
    t.start()

# Add ports to queue
for worker in range(start_port, end_port + 1):
    queue.put(worker)

# Wait until complete
queue.join()

print(Fore.YELLOW + "\nScanning Completed.")
print(Fore.CYAN + f"Time Finished: {datetime.now()}")

log_file.close()