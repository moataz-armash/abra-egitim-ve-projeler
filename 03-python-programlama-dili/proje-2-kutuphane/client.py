import zmq

context = zmq.Context()
socket = context.socket(zmq.REQ)
socket.connect("tcp://localhost:5555")

socket.send_json({"islem": "iade_et", "ISBN": "5555", "kullanici": "moataz"})
cevap = socket.recv_json()
print("Sunucudan cevap: ", cevap)