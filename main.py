import time
import random
data = "ThisIsMyData"
packet_size = 3
packets = []
for i in range(0,len(data),packet_size):
    chunk = data[i:i+packet_size]

    packet = {
        "seq" : i,
        "len" : len(chunk),
        "data" : chunk
    }
    packets.append(packet)

random.shuffle(packets)
packet_sent = []

lost_packets = []
def sending():
    for i, packet in enumerate(packets):
        if random.random()  < 0.4:
            print(f"packet lost : {packet}")
            lost_packets.append(packet)
            continue
    
        print(f"Sending => {i+1} : {packet}")
        packet_sent.append(packet)
        print("----------------------------------------------------")
        time.sleep(1)

def resending():
    global lost_packets
    still_lost = []
    for packet in lost_packets:
        if random.random() < 0.2:
            print(f"resend failed : {packet}")
            still_lost.append(packet)
            continue

        print(f"resending packet {packet}")
        packet_sent.append(packet)
        time.sleep(1)

    lost_packets = still_lost
sending()

while lost_packets:
    print("\nRetrying lost packets...\n")
    resending()

packet_received = packet_sent.copy()
packet_received.sort(key = lambda x : x["seq"])
received = ""
for packet in packet_received:
    received += packet["data"]
print(f"Received Data => {received}")
