import bluetooth

server_sock = bluetooth.BluetoothSocket(bluetooth.RFCOMM)
server_sock.bind(("", 1))
server_sock.listen(1)

print("Waiting for connection...")
client_sock, address = server_sock.accept()
print(f"Connected to {address}")

while True:
    data = "Speed: 30 km/h, Battery: 80%"
    client_sock.send(data)
    time.sleep(1)
