from pathlib import Path
from datetime import datetime

# сохранение результатов в txt
def save_results(ip: str, ports: dict[int, dict[str, str]]) -> None:
    base_dir = Path(__file__).resolve().parent.parent
    file_time = datetime.now().strftime('%d_%m_%Y_%H-%M')
    human_time = datetime.now().strftime('%d.%m.%Y %H:%M')
    filename = f"port_statistic_{file_time}.txt"
    target_path = base_dir / 'saves' / filename
    target_path.parent.mkdir(parents=True, exist_ok=True)

    with open(target_path, 'w', encoding='utf-8') as f:
        f.write(f'Дата и время сканирования: {human_time}\n')
        f.write(f'Результат сканирования {ip}:\n')
        f.write(f"{'port':>4}\t{'status':>6}\t{'flag':>2}\n")
        for port in ports:
            status = ports[port]['status']
            flag = ports[port]['flag']
            f.write(f'{port:>4}\t{status:>6}\t{flag:>2}\n')
    
    print(f'Полная статистика сохранена по пути: {target_path.resolve()}')