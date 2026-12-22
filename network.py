import os
import psutil
import socket 
import ipaddress

# Получение айпи и маски
def get_network_info():
    for interface, addrs in psutil.net_if_addrs().items():
        for addr in addrs:
            if addr.family == socket.AF_INET: #IPv4
                ip = addr.address
                mask = addr.netmask
                if ip != "127.0.0.1": # not localhost
                    return ip, mask, interface
    return None, None, None

# Определение сети по айпи и маске 
def get_network(ip, mask):
    network = ipaddress.IPv4Network(f"{ip}/{mask}", strict=False)
    return network

# Проверка в одной ли сети два адреса
def same_network(ip1, ip2, mask):
    net1 = ipaddress.IPv4Network(f"{ip1}/{mask}", strict=False)
    net2 = ipaddress.IPv4Network(f"{ip2}/{mask}", strict=False)
    return net1 == net2

# Проверка связи(пинг)
def ping(host):
    import subprocess
    param = "-n" if os.name == "nt" else "-c"
    result = subprocess.run(["ping", param, "1", host], capture_output=True, encoding="cp866")
    return result.returncode == 0

if __name__ == "__main__":
    ip, mask, iface = get_network_info()
    print(f"Интерфейс: {iface}")
    print(f"IP: {ip}, Маска: {mask}")

    network = get_network(ip, mask)
    print(f"Сеть: {network}")

    # ПРимер проверки двух адресов
    ip2 = "192.168.1.3"
    print(f"IP {ip2} в той же сети? {same_network(ip, ip2, mask)}")

    # Пинг
    target = "8.8.8.8"
    print(f"Пинг {target}: {'OK' if ping(target) else 'FAIL'}")