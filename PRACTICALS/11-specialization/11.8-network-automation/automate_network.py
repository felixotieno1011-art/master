import time

# The 500 routers we need to update
routers = [
    {"hostname": "router-nairobi-01", "ip": "10.0.1.1"},
    {"hostname": "router-mombasa-02", "ip": "10.0.2.1"},
    {"hostname": "router-kisumu-03", "ip": "10.0.3.1"},
    {"hostname": "router-eldoret-04", "ip": "10.0.4.1"},
    # Imagine this list goes on for 500 routers...
]

new_password = "SuperSecurePassword123!"

def update_password(router):
    """Simulates connecting to a router and changing the password."""
    print(f"Connecting to {router['hostname']} ({router['ip']})...")
    
    # In a real script, this is where you would use Netmiko or Paramiko
    # to SSH into the router and send the command.
    
    # We simulate the time it takes to connect and apply the config
    time.sleep(1) 
    
    print(f"✅ Password updated on {router['hostname']}")

def main():
    print(f"Starting password update for {len(routers)} routers...\n")
    
    start_time = time.time()
    
    # This is the magic. A for loop that processes every router.
    for router in routers:
        update_password(router)
        
    end_time = time.time()
    total_time = round(end_time - start_time, 2)
    
    print(f"\n🎉 All {len(routers)} routers updated in {total_time} seconds.")

if __name__ == "__main__":
    main()
