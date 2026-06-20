from scapy.all import IP, TCP, sr1

# логика сканирования порта
def scan_port(ip: str, port: int) -> tuple[str, str]:
    packet = IP(dst=ip)/TCP(dport=port, flags='S')
    resp = sr1(packet, timeout=1, verbose=0)

    if resp is None:
        return 'filtered', '-'
    
    if not resp.haslayer(TCP):
        return 'unknown', '-'
    
    tcp_layer = resp.getlayer(TCP)
    if tcp_layer.flags == 0x14:
        return 'closed', str(tcp_layer.flags)
    elif tcp_layer.flags == 0x12:
        return 'open', str(tcp_layer.flags)
    
    return 'unknown', '-'

# сканирование портов по IP
def scan_host(ip: str, ports: list[int]) -> dict[int, dict[str, str]]:
    results = {}
    for port in ports:
        data = scan_port(ip, port)
        results[port] = {'status': data[0], 'flag': data[1]}
    return results