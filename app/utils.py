from colorama import Fore

# вывод результатов
def display_results(ports: dict[int, dict[str, str]], mode: str) -> None:
    if mode == 'none':
        print('Вывод отключён параметрами запуска.')
        return
    
    print(f"{'port':>4}\t{'status':>6}\t{'flag':>2}")

    if mode == 'open':
        for port in ports:
            status = ports[port]['status']
            flag = ports[port]['flag']
            if status == 'open':
                colored_status = Fore.GREEN + status + Fore.RESET
                print(f'{port:>4}\t{colored_status:>6}\t{flag:>2}')
    elif mode == 'all':
        for port in ports:
            status = ports[port]['status']
            flag = ports[port]['flag']
            match status:
                case 'open':
                    colored_status = Fore.GREEN + status + Fore.RESET
                case 'closed':
                    colored_status = Fore.RED + status + Fore.RESET
                case 'filtered':
                    colored_status = Fore.MAGENTA + status + Fore.RESET
                case 'unknown':
                    colored_status = Fore.WHITE + status + Fore.RESET

            print(f'{port:>4}\t{colored_status:>6}\t{flag:>2}')
    

# парсинг входного диапазона 
def parse_ports(ports: list[int], type_of_ports_data: str) -> list[int]:
    if type_of_ports_data == 'range':
        start, end = ports
        return list(range(start, end + 1))
    return ports