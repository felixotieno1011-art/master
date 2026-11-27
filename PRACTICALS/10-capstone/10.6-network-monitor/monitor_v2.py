import time
import json
import datetime
import httpx

# Config: The targets we want to monitor
TARGETS = [
    {"name": "Google IP", "url": "http://8.8.8.8", "type": "ip"},
    {"name": "Google Domain", "url": "https://google.com", "type": "domain"},
    {"name": "My Portfolio", "url": "https://felix-portfolio-felix-933a.vercel.app", "type": "domain"}
]

def check_target(target):
    """Check a URL and return the response time or None if it fails."""
    start = time.time()
    try:
        # Send a GET request with a 5-second timeout
        response = httpx.get(target["url"], timeout=5.0)
        elapsed = (time.time() - start) * 1000 # Convert to ms
        
        return {
            "name": target["name"],
            "url": target["url"],
            "status": response.status_code,
            "time_ms": round(elapsed, 2),
            "success": True
        }
    except Exception as e:
        return {
            "name": target["name"],
            "url": target["url"],
            "status": None,
            "error": str(e),
            "success": False
        }

def main():
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    results = []

    print(f"=== Network Check at {now} ===")
    
    for target in TARGETS:
        result = check_target(target)
        results.append(result)
        
        if result["success"]:
            print(f"✅ {result['name']}: {result['time_ms']} ms (Status: {result['status']})")
        else:
            print(f"❌ {result['name']}: FAILED ({result['error']})")

    # Save to a JSON file (append as new line)
    with open("network_log.json", "a") as f:
        f.write(json.dumps({"timestamp": now, "results": results}) + "\n")

if __name__ == "__main__":
    main()
