import socket #this is a tool for network
#storage set up

target_ip = "127.0.0.1"

port_scan =[21, 22, 80, 443, 8000]
print(f"Starting to scan on{target_ip}")
#automation loop
for port in port_scan: #we use for loop to check every port in the list
    connection = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #thie lines creates the phone to call the network
    connection.settimeout(1) #wait one second

    result = connection.connect_ex((target_ip, port)) #if the door is open the connect_ex returns 0

    #the logic(decision)
    if result == 0:
        print(f"The port is open: {port}:OPENED")
    else:
        print(f"The port is closed: {port}:CLOSED")

    connection.close() #this clean up the storage

print("s---can Complete--")
