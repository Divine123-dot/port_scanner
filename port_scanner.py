
import socket #this is a tool for network
#storage set up
from concurrent.futures import ThreadPoolExecutor
from threading import Lock
import argparse


def parse_args():
    parser = argparse.ArgumentParser(description="Simple TCP port and banner scanner")
    parser.add_argument("target", help="IP address or hostname to scan")
    parser.add_argument("--ports", default="21,22,80,443,8000", help="Comma-separated list of ports")

    return parser.parse_args()
print_lock = Lock()
common_ports = {21:"FTP", 22:"SHH", 80:"HTTP", 443:"HTTPS", 8000:"HTTP-Alt"} #storage of the common ports that map thier service


def scan_port(port):
    connection = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #thie lines creates the phone to call the network
    connection.settimeout(1) #wait one second

    try:
        result = connection.connect_ex((target_ip, port)) #if the door is open the connect_ex returns 0

    #the logic(decision)
        if result == 0:
            with print_lock:
                print(f"The port is open: {port}:OPENED")

        #---Banner grabbing starts from here---
            banner = ""
            try:
                if port in [80, 8000]:

                #probe activates services (like HTTP/80/8000) that wait for client input
                    probe = f"GET / HTTP/1.0\r\n\r\n".encode()
                    connection.send(probe)
                elif port == 443: #HTTPS requires SSl wripping: skipping plain socket send for 443
                  pass
            # receive the raw response data (up to 1024 bytes)
                data = connection.recv(1024)

            #Decode bytes to string, ignoring any invalid bytes, and strip whitespace

                banner = data.decode(errors="ignore").strip()
                if banner:   #grab just the first line of the banner for clean output
                    banner = banner.splitlines()[0]

            except socket.timeout:
                banner="(no banner-time out)"
            except Exception as e:
                banner = f"(error grabbing banner: {e})"

    #fallback if the connection turned empty bytes

            if not banner:
                service_guess = common_ports.get(port, "Unknow service")
                banner = f"(no banner-guessed service: {service_guess})"

            with print_lock:

                print(f" Banner: {banner}")    #banner grabbing ends her

        else:
            with print_lock:
                print(f"The port is closed: {port}:CLOSED")

    finally:
        connection.close() #this clean up the storage

if __name__ == "__main__":

    #parse arguments from commad line
    args = parse_args()
    #assign tagert_ip frpm the postion commond linge argument
    target_ip = args.target
    port_scan = [int(p.strip()) for p in args.ports.split(",")]

    

    print(f"Starting to scan on {target_ip}")



    with ThreadPoolExecutor(max_workers=20) as excutor:
        excutor.map(scan_port,port_scan) #it runs up 20 treads in parrell

    print("scan Complete--")

