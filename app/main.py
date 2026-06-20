from scanner import scan_host
from storage import save_results
from utils import parse_ports, display_results
from validation import mode_validation, validate_ports_input
import typer

# основная функция
def main(
        ip: str = typer.Option('localhost', '-i', help='IP'), 
        ports: str = typer.Option('1-100', '-p', help='PORT/RANGE OF PORTS'), 
        mode: str = typer.Option('open', '-m', help='DISPLAYING MODE')
    ) -> None:

    if not mode_validation(mode):
        return
    
    validated_ports, type_of_ports_data = validate_ports_input(ports)

    if type_of_ports_data is None:
        return
    
    ports_list = parse_ports(validated_ports, type_of_ports_data)

    results = scan_host(ip, ports_list)
    
    display_results(results, mode)
    save_results(ip, results)

if __name__ == '__main__':
    typer.run(main)