from app.utils import parse_ports
import pytest

@pytest.mark.parametrize('ports_start_end, type_of_ports_data, expected', [
    ([1, 5], 'range', [1, 2, 3, 4, 5]),
    ([1, 2], 'range', [1, 2]),
    ([1], 'single', [1])
])

def test_parse_ports(ports_start_end, type_of_ports_data, expected):
    assert parse_ports(ports_start_end, type_of_ports_data) == expected