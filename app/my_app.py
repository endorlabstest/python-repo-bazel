import requests
from utils.ip_formatter import format_ip_report
from utils.yaml_utils import config_summary
from utils.template_utils import render_ip_html
from utils.xml_utils import build_ip_xml


def get_external_ip():
    response = requests.get("https://api.ipify.org?format=json")
    ip = response.json()["ip"]
    return ip

def main():
    ip = get_external_ip()
    report = format_ip_report(ip)
    timestamp = report.split("Fetched At : ")[1]
    print(report)
    print()
    print(config_summary("host: example.com\nport: 8080\nenv: production"))
    print()
    print(render_ip_html(ip, timestamp))
    print()
    print(build_ip_xml(ip, timestamp))

if __name__ == "__main__":
    main()

