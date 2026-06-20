ALLOWED_MODES = {'open', 'all', 'none'}

# валидация режима
def mode_validation(mode: str) -> bool:
    if mode not in ALLOWED_MODES:
        print('Некорректное значение mode.\n' \
        'Допустимые режимы: all, open, none\n' \
        'Пример правильного ввода: -i 127.0.0.1 -p 1-80 -m all')
        return False
    return True

def validate_ports_input(port_range: str) -> tuple[list[int] | None, str | None]:
    try:
        port_range_list = list(map(int, port_range.split('-')))
    except ValueError:
        print('Ошибка ввода порта/диапазона портов. Ввод невозможно представить в виде числа/чисел')
        print('Допустимый формат ввода диапазона порта/диапазона портов: 32/1-100')
        return None, None
    
    if len(port_range_list) > 2:
        print('Ошибка ввода диапазона портов. Должно быть только два целых положительных десятичных числа')
        return None, None
    
    if len(port_range_list) == 1 or port_range_list[0] == port_range_list[1]:
        if port_range_list[0] < 1 or port_range_list[0] > 65535:
            print('Ошибка ввода порта. Порт должен попадать в диапазон от 1 до 65535.')
            return None, None
        return [port_range_list[0]], 'single'
    
    if len(port_range_list) != 2:
        print('Ошибка ввода диапазона портов.')
        print('Допустимый формат ввода диапазона портов: 1-65535, где 1 - минимальное значение, а 65535 - максимальное')
        return None, None
    
    start, end = port_range_list
    
    if start < 1 or end > 65535:
        print('Ошибка ввода диапазона портов. Начальный порт меньше 1 или конечный порт имеет слишком большое значение.')
        print('Допустимый формат ввода начального значения: x >= 1, y <= 65535')
        return None, None
    
    if start > end:
        print('Ошибка ввода диапазона портов. Начальный порт больше, чем конечный.')
        print('Допустимый формат ввода диапазона портов: x-y,' \
        ' где целое положительное десятичное число x <= целое положительное десятичное число y')
        return None, None
    
    return port_range_list, 'range'
    