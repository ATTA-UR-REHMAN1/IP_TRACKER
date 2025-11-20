import requests

def get_ip_location(ip):
    try:
        url = f"http://ip-api.com/json/{ip}"
        response = requests.get(url)
        data = response.json()

        if data["status"] == "success":
            print(f"IP Address: {ip}")
            print(f"Country: {data['country']}")
            print(f"Region: {data['regionName']}")
            print(f"City: {data['city']}")
            print(f"ISP: {data['isp']}")
            print(f"Latitude: {data['lat']}")
            print(f"Longitude: {data['lon']}")
            print(f"Timezone: {data['timezone']}")
        else:
            print("Invalid or private IP address")

    except Exception as e:
        print("Error:", e)

# Example usage:
ip = input("Enter malicious IP: ")
get_ip_location(ip)
