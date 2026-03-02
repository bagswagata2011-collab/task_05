# simple_packet_analyzer.py

# Import required libraries
from scapy.all import sniff, IP, TCP, UDP, ICMP

# from scapy.all import conf
from scapy.all import sniff

from datetime import datetime
import csv
import os
import sys




# ---------------------------------------------------
# Step 1: Create CSV File (Only If Not Exists)
# ---------------------------------------------------

file_name = "packet_log.csv"

# If file does not exist, create it and write header
if not os.path.exists(file_name):
    with open(file_name, mode="w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Time",
            "Source IP",
            "Destination IP",
            "Protocol",
            "Source Port",
            "Destination Port"
        ])

    print("CSV file created successfully.")
else:
    print("CSV file already exists. Data will be appended.")


# ---------------------------------------------------
# Step 2: Define Function to Process Each Packet
# ---------------------------------------------------

def process_packet(packet):

    # Check if packet contains IP layer
    if IP in packet:

        # Get current time
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Get source and destination IP
        source_ip = packet[IP].src
        destination_ip = packet[IP].dst

        protocol = "OTHER"
        source_port = ""
        destination_port = ""

        # Check protocol type
        if TCP in packet:
            protocol = "TCP"
            source_port = packet[TCP].sport
            destination_port = packet[TCP].dport

        elif UDP in packet:
            protocol = "UDP"
            source_port = packet[UDP].sport
            destination_port = packet[UDP].dport

        elif ICMP in packet:
            protocol = "ICMP"

        # Save data to CSV file
        try:
            with open(file_name, mode="a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([
                    current_time,
                    source_ip,
                    destination_ip,
                    protocol,
                    source_port,
                    destination_port
                ])

        except Exception as error:
            print("Error writing to file:", error)

        # Print packet info on screen
        print(f"{protocol} | {source_ip} -> {destination_ip}")


# ---------------------------------------------------
# Step 3: Start Packet Capture
# ---------------------------------------------------

def start_sniffing():
    print("\nStarting packet capture...")
    print("Press Ctrl+C to stop.\n")

    try:
        sniff(prn=process_packet, store=False)

    except PermissionError:
        print("Permission denied! Run the script as Administrator/root.")
        sys.exit()

    except KeyboardInterrupt:
        print("\nPacket capture stopped by user.")

    except Exception as error:
        print("Unexpected error:", error)


# ---------------------------------------------------
# Step 4: Run Program
# ---------------------------------------------------

if __name__ == "__main__":
    start_sniffing()