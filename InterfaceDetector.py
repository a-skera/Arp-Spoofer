from scapy.all import get_if_list, get_if_addr, get_if_hwaddr

def InterfaceDetector():
    interfaces = []

    for iface in get_if_list():
        try:
            ip = get_if_addr(iface)
            mac = get_if_hwaddr(iface)

            if ip and ip != "0.0.0.0":
                interfaces.append({
                    "name": iface,
                    "ip": ip,
                    "mac": mac
                })

        except Exception:
            continue

    return interfaces
