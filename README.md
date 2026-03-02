# 🛰️ Simple Network Packet Analyzer (Python)

A simple Network Packet Analyzer built using **Python** and **Scapy**.  
This project captures live network packets, extracts important information, and stores it in a CSV file.

---

## 📌 Project Overview

This tool:

- Captures live network traffic
- Detects protocol type (TCP, UDP, ICMP)
- Extracts source and destination IP addresses
- Extracts port numbers (for TCP/UDP)
- Logs packet data into a CSV file
- Displays packet information in real-time

This project is ideal for beginners learning:
- Networking basics
- Cybersecurity fundamentals
- Packet inspection
- Python file handling

---

## 🛠️ Technologies Used

- Python 3.x
- Scapy (Packet capturing library)
- CSV module
- Datetime module
- OS module

---

## ⚙️ How It Works

1. Creates a CSV file if it does not exist.
2. Starts capturing network packets.
3. For each packet:
   - Checks if it contains IP layer.
   - Detects protocol (TCP, UDP, ICMP).
   - Extracts source & destination IP.
   - Extracts port numbers (if available).
   - Saves information into CSV file.
   - Prints packet details to console.

---

## ▶️ How To Run

### Step 1: Install Python
Download from:
https://python.org

---

### Step 2: Install Scapy

```bash
pip install scapy

### step 3 : install nmap 

https://npcap.com/#download

Npcap 1.87 installer for Windows 7/2008R2, 8/2012, 8.1/2012R2, 10/2016, 2019, 11 (x86, x64, and ARM64).

download .exe file and install it 


### then run the file 
task_05.py