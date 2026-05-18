import random


def generate_random_ip():
    return f"192.168.1.{random.randint(0,20)}"#creates a random ip address that makes our src_ip

def check_firewall_rules(ip, rules):#checks to see if IP is inside of rules and if it is not allow it through 
    for rule_ip, action in rules.items():
        if ip ==rule_ip:
            return action
        return "allow"
    

def main():#firewall rules function 
    firewall_rules ={
        "192.168.1.1": "block",
        "192.168.1.4": "block",
        "192.168.1.9": "block",
        "192.168.1.13": "block",
        "192.168.1.16": "block",
        "192.168.1.19": "block"
    }#six ip adresses that we do not want in our firewall

    for _ in range(12):
        ip_address = generate_random_ip()
        action = check_firewall_rules(ip_address, firewall_rules)
        random_number = random.randint(0,9999)
        print(f"IP: {ip_address}, Action: {action}, Random: {random_number}")







if __name__ == "__main__":
    main()