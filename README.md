# Arp-Spoofer
Arp Spoofing tool for ethical and educational use.  


`ArpA.py` is an interactive ARP spoofing utility.

It:
- Detects available network interfaces and lets the user choose one.
- Prompts for a victim IP and the IP address to claim.
- Resolves the victim’s MAC address.
- Builds a Scapy Ethernet/ARP packet with an ARP “is-at” reply.
- Sends the constructed packet repeatedly if the user chooses “y.”

This script can disrupt or expose network traffic and should only be used in an authorized lab or with explicit permission.


NOTICE: The interface detector is very important in situations such as VMs or specific NICs that were assigned to a specific LANs.
