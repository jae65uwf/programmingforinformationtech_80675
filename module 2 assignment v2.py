#You are tasked with building a lightweight policy engine for a network gateway.
#The gateway receives incoming network packets containing an IP address, target port,
#and access request flag. Your script must process a batch of incoming requests and
#print an access verdict (ALLOW, DENY, or ALERT).

#simulated network connection requests where each request is represented as a sub
#list/structure containing Source IP, Target Port, and Protocol
network_requests = [
    ["192.168.1.50", 22, "TCP"],
    ["10.0.0.15", 80, "TCP"],
    ["203.0.113.5", 23, "TCP"],
    ["192.168.1.100", 443, "TCP"],
    ["198.51.100.77", 3389, "TCP"]
]
total_inspected = 0
total_allowed = 0
total_denied = 0
total_alerts = 0


# displaying the list structured by elements
for request in network_requests:
    source_ip = request[0]
    target_port = request[1]
    protocol = request[2]

    print(f"Processing Request -> IP: {source_ip} | Port: {target_port} | Protocol: {protocol}")

    #evaluate traffic using:
    #DENY:Any traffic targeting Port 23 (Telnet is prohibited across the enterprise).
    #ALERT:Any traffic targeting Port 3389 from an external IP (IPs not starting with "192.168." or "10.").
    #ALLOW:All other internal traffic targeting standard ports (22, 80, 443).

    if target_port == 23:
      answer ="DENY"
      print("DENY")
    elif target_port == 3389 and not (source_ip.startswith("192.168.") or source_ip.startswith("10.")):
      answer ="ALERT"
      print("ALERT")
    elif target_port in [22, 80, 443]:
      answer ="ALLOW"
      print('ALLOW')
    else:
      answer ="DENY"
      print('DENY')

    if answer == 'ALLOW':
      total_allowed += 1
    elif answer == 'DENY':
      total_denied += 1
    elif answer == 'ALERT':
      total_alerts += 1

    total_inspected += 1

print(f"Total Requests Inspected: {total_inspected}")
print(f"Total Requests Allowed: {total_allowed}")
print(f"Total Requests Denied: {total_denied}")
print(f"Total Alerts: {total_alerts}")

