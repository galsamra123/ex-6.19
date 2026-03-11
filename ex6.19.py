"""
EX 6.19
Author: Gal Heichal Samra
Program Name: EX 6.19
Description: the program gets a remote computer ip and
             prints a list of open ports from 20 to 1024
Date: 11.3.26
"""

import logging
from scapy.layers.inet import IP, TCP
from scapy.sendrecv import sr1

# Constants
OTHER_IP = "192.168.1.159"  # my own pc ip
PORT_AMOUNT = 6
STARTING_PORT = 133


def create_packet(i):
    packet = IP(dst=OTHER_IP) / TCP(dport=i, flags='S')
    logging.info("sending packet %s", packet)
    return packet


def main():
    for i in range(STARTING_PORT, STARTING_PORT + PORT_AMOUNT):
        try:
            response = sr1(create_packet(i), timeout=1, verbose=0)
            if response is None:
                print("port: ", i, "no response")
            elif response.haslayer(TCP):
                tcp_flags = response.getlayer(TCP).flags
                if tcp_flags == 0x12:
                    print("port: ", i, "is open")
                elif tcp_flags == 0x14:
                    print("port: ", i, "is closed")
        except Exception as e:
            logging.error("for port: ", i, "the error is: ", e)


if __name__ == "__main__":
    # Logging (same style you used)
    logging.basicConfig(
        filename="6.19.log",
        level=logging.INFO,
        format="%(asctime)s %(name)s - %(levelname)s - %(message)s",
    )
    main()
    logging.info("other ip = %s", OTHER_IP)
    logging.info("port amount = %s", PORT_AMOUNT)
