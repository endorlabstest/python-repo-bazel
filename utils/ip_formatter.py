from dateutil import tz
from datetime import datetime


def format_ip_report(ip):
    """Return a formatted string with the IP address and current local timestamp."""
    local_tz = tz.tzlocal()
    now = datetime.now(tz=local_tz)
    timestamp = now.strftime("%Y-%m-%d %H:%M:%S %Z")
    return f"IP Address : {ip}\nFetched At : {timestamp}"
