from app.validation import validate_ports_input, mode_validation
import pytest

@pytest.mark.parametrize('ports_start_end, expected',[
    ('1-5', ([1, 5], 'range')),
    ('65534-65535', ([65534, 65535], 'range')),
    ('1-1', ([1], 'single')),
    ('1', ([1], 'single')),
    ('65535', ([65535], 'single')),
    ('65536', (None, None)),
    ('65535-65536', (None, None)),
    ('3-2', (None, None)),
    ('0', (None, None)),
    ('0-10', (None, None)),
    ('-5-1', (None, None)),
    ('2-2-0', (None, None)),
    ('1-1-0', (None, None))
])

def test_validate_ports_input(ports_start_end, expected):
    assert validate_ports_input(ports_start_end) == expected

@pytest.mark.parametrize('mode, expected', [
    ('all', True),
    ('open', True),
    ('none', True),
    ('closed', False),
    ('opened', False)
])

def test_mode_validation(mode, expected):
    assert mode_validation(mode) is expected