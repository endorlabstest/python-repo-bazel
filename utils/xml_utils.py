from lxml import etree


def build_ip_xml(ip, timestamp):
    root = etree.Element("report")
    etree.SubElement(root, "ip").text = ip
    etree.SubElement(root, "timestamp").text = timestamp
    return etree.tostring(root, pretty_print=True).decode()
