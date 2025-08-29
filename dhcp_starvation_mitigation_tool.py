from scapy.all import *
import time
import threading
from collections import defaultdict
# Display creator name
print("DHCP Starvation Mitigation Tool - Created by Harsh Kanojia")
# Configuration (prompted at runtime)
interface = input("Enter network interface (e.g., ens33): ")
max_requests_per_mac = int(input("Enter max DHCP requests per MAC per minute (e.g., 10): "))
lease_check_interval = int(input("Enter lease check interval in seconds (e.g., 60): "))
dhcp_server_ip = input("Enter DHCP server IP (e.g., 192.168.100.6): ")
# Track request counts and timestamps per MAC
request_counts = defaultdict(lambda: defaultdict(int))
last_reset_time = time.time()
# Store active leases (MAC -> IP)
active_leases = {}
# Rate limit DHCP Discover packets
def monitor_dhcp_traffic():
    global last_reset_time
    def handle_packet(pkt):
        if DHCP in pkt and pkt[DHCP].options[0][1] == 1:  # DHCP Discover
            mac = pkt[Ether].src
            current_time = time.time()
            if current_time - last_reset_time > 60:  # Reset every minute
                request_counts.clear()
                last_reset_time = current_time
            request_counts[mac][int(current_time)] += 1
            requests_per_minute = sum(request_counts[mac].values())
            if requests_per_minute > max_requests_per_mac:
                print(f"Rate limit exceeded for MAC {mac}, dropping packet")
                return  # Drop packet by not forwarding
            print(f"Allowed DHCP Discover from MAC {mac}")
    sniff(filter="udp and (port 67 or 68)", prn=handle_packet, iface=interface, store=0)
# Check and release stale leases
def manage_leases():
    while True:
        current_time = time.time()
        for mac, ip in list(active_leases.items()):
            if current_time - active_leases[mac] > lease_check_interval:  # Lease timeout
                print(f"Releasing stale lease for MAC {mac}, IP {ip}")
                del active_leases[mac]
                # Simulate lease release (in real scenario, update DHCP server)
        time.sleep(lease_check_interval)
# Update active leases on valid DHCP transactions
def update_leases(pkt):
    if DHCP in pkt and pkt[DHCP].options[0][1] in [2, 5]:  # DHCP Offer or ACK
        mac = pkt[Ether].dst
        ip = pkt[BOOTP].yiaddr
        if ip:
            active_leases[mac] = time.time()
            print(f"Updated lease: MAC {mac} -> IP {ip}")
# Main function
def main():
    print("Starting DHCP Starvation Mitigation...")
    traffic_thread = threading.Thread(target=monitor_dhcp_traffic)
    lease_thread = threading.Thread(target=manage_leases)
    traffic_thread.daemon = True
    lease_thread.daemon = True
    traffic_thread.start()
    lease_thread.start()
    # Sniff for lease updates in main thread
    sniff(filter="udp and (port 67 or 68)", prn=update_leases, iface=interface, store=0)
if __name__ == "__main__":
    main()
