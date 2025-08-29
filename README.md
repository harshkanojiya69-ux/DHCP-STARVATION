DHCP Security Tools by Harsh Kanojia
Welcome to the DHCP Security Tools repository! This project, created by Me - Harsh Kanojia, includes two Python scripts designed for educational purposes and as a part of my assignment at Deakin University Gift City Campus to explore and mitigate DHCP-related security vulnerabilities in a controlled lab environment. Developed and tested on August 29, 2025, at 06:30 PM IST, these tools demonstrate a DHCP starvation attack and its mitigation, leveraging the Scapy library for network packet manipulation.
Tools Overview
1. dhcp_starvation.py - DHCP Starvation Attack Tool

Purpose: Simulates a DHCP starvation attack to exhaust the IP address pool of a DHCP server, blocking legitimate clients, and optionally deploys a rogue DHCP server.
Functionality:

Floods the DHCP server with fake DHCP Discover packets using random MAC addresses.
Depletes the IP pool (e.g., 192.168.100.10–192.168.100.20) on a network like 192.168.100.0/24.
Transitions to rogue mode, assigning a malicious IP (e.g., 192.168.100.200) to clients.


Usage: Runs on a Kali Linux VM (e.g., 192.168.100.4), targeting an Ubuntu DHCP server (e.g., 192.168.100.6), affecting a client (e.g., 192.168.100.5).
Tested: Successfully demonstrated pool exhaustion and rogue IP assignment on August 29, 2025.

2. dhcp_mitigation.py - DHCP Starvation Mitigation Tool

Purpose: Mitigates DHCP starvation attacks by limiting request rates and managing leases to protect the IP pool and client connectivity.
Functionality:

Limits DHCP Discover requests per MAC (e.g., 10 per minute).
Releases stale leases (e.g., every 60 seconds) to reclaim IPs.
Ensures the client retains a valid IP (e.g., 192.168.100.5).


Usage: Runs on the Ubuntu DHCP server (e.g., 192.168.100.6) to counter attacks from a Kali VM (e.g., 192.168.100.4).
Tested: Effectively mitigated the starvation attack, verified on August 29, 2025.

Features

Customizable: User inputs for network interface, IPs, rate limits, and intervals.
Real-time Monitoring: Logs actions for analysis.
Visualization: Compatible with Wireshark (bootp and bootp.option.type == 2 filters).

Prerequisites

OS: Ubuntu (server) and Kali Linux (attacker) VMs.
Python: Version 3.x.
Dependencies:

Install Scapy: sudo pip3 install scapy.
Update cryptography: sudo pip3 install --upgrade cryptography.


Privileges: Requires sudo for packet sniffing.

Installation

Clone the repository:
textgit clone https://github.com/yourusername/dhcp_tools.git
cd dhcp_tools

Install dependencies:
textsudo apt update
sudo apt install python3 python3-pip
sudo pip3 install --upgrade cryptography
sudo pip3 install scapy


Usage
Running dhcp_starvation.py

On Kali VM:
textsudo python3 dhcp_starvation.py

Input: Interface (e.g., ens33), DHCP server IP (e.g., 192.168.100.6), attacker IP (e.g., 192.168.100.4), client MAC (optional).
Observe pool exhaustion and rogue IP in Wireshark.

Running dhcp_mitigation.py

On Ubuntu server:
textsudo python3 dhcp_mitigation.py

Input: Interface (e.g., ens33), max requests (e.g., 10), interval (e.g., 60), server IP (e.g., 192.168.100.6).
Monitor mitigation logs and client IP retention.

Demonstration

Attack: Use Wireshark (bootp) to show flood of Discover packets and pool exhaustion.
Mitigation: Filter bootp.option.type == 2 to verify limited Offers and client success.

Important Notes

Lab Use Only: These tools are for educational purposes in isolated environments. Misuse can disrupt networks.
License: MIT - Free for use and modification with attribution.

Contributing
Feel free to fork, enhance, or report issues. Contact Harsh Kanojia for collaboration.
Acknowledgements

Tested in a virtual lab setup on August 29, 2025.
Thanks to the Scapy community for robust packet handling.
