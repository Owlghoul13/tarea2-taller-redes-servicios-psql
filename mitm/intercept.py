import sys, random
from netfilterqueue import NetfilterQueue
from scapy.all import IP, TCP, Raw

MODE = sys.argv[1] if len(sys.argv) > 1 else "observe"
STARTUP_VERSION = b'\x00\x03\x00\x00'
TRIGGER = b"FUZZMARKER"

def rebuild(pkt, new_payload):
    pkt[Raw].load = new_payload
    del pkt[IP].len
    del pkt[IP].chksum
    del pkt[TCP].chksum
    return bytes(pkt)

def callback(packet):
    pkt = IP(packet.get_payload())
    if not (pkt.haslayer(TCP) and pkt.haslayer(Raw)):
        packet.accept(); return

    data = pkt[Raw].load
    msg_type = chr(data[0]) if data[0] < 128 else None
    is_startup = (len(data) > 8 and data[4:8] == STARTUP_VERSION)
    is_trigger_query = (msg_type == 'Q' and TRIGGER in data)

    if MODE == "fuzz1" and is_trigger_query:
        garbage = bytes(random.randint(0, 255) for _ in range(random.randint(5, 60)))
        new_payload = b'Q' + (len(garbage) + 4).to_bytes(4, 'big') + garbage
        packet.set_payload(rebuild(pkt, new_payload)); packet.accept(); return

    if MODE == "fuzz2" and is_trigger_query:
        fake_len = random.randint(5000, 9999)
        new_payload = data[0:1] + fake_len.to_bytes(4, 'big') + data[5:]
        packet.set_payload(rebuild(pkt, new_payload)); packet.accept(); return

    if MODE == "mod_startup" and is_startup:
        new_payload = data[:4] + b'\x00\x05\x00\x00' + data[8:]
        packet.set_payload(rebuild(pkt, new_payload)); packet.accept(); return

    if MODE == "mod_qlen" and is_trigger_query:
        real_len = int.from_bytes(data[1:5], 'big')
        bad_len = real_len + 50
        new_payload = data[0:1] + bad_len.to_bytes(4, 'big') + data[5:]
        packet.set_payload(rebuild(pkt, new_payload)); packet.accept(); return

    if MODE == "mod_rowdesc" and msg_type == 'T':
        corrupted = bytearray(data)
        corrupted[7] = 0xFF
        packet.set_payload(rebuild(pkt, bytes(corrupted))); packet.accept(); return

    packet.accept()

nfqueue = NetfilterQueue()
nfqueue.bind(0, callback)
print(f"[*] Modo activo: {MODE} (disparador: '{TRIGGER.decode()}')")
try:
    nfqueue.run()
except KeyboardInterrupt:
    pass
