from collections import Counter

log_file = "auth.log"

ip_addresses = []

with open(log_file, "r") as file:
    for line in file:
        if "Failed password" in line:
            parts = line.split()
            ip = parts[5]
            ip_addresses.append(ip)

counter = Counter(ip_addresses)

print("Suspicious Login Attempts:\n")

for ip, count in counter.items():
    if count > 2:
        print(f"WARNING: {ip} attempted login {count} times")