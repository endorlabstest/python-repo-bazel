import requests
from utils.ip_formatter import format_ip_report


def get_external_ip():
    response = requests.get("https://api.ipify.org?format=json")
    ip = response.json()["ip"]
    return ip

def main():
    ip = get_external_ip()
    print(format_ip_report(ip))

if __name__ == "__main__":
    main()

