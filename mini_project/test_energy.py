from energy_monitor import calculate_energy_financials


def test_no_discount():
    devices = [
        {
            "id": "M01",
            "location": "A",
            "old_index": 0,
            "new_index": 10000,
            "status": "Normal"
        }
    ]

    total, discount, cost = calculate_energy_financials(devices)

    assert total == 10000
    assert discount == 0
    assert cost == 30000000


def test_exact_discount_threshold():
    devices = [
        {
            "id": "M01",
            "location": "A",
            "old_index": 0,
            "new_index": 50000,
            "status": "Normal"
        }
    ]

    total, discount, cost = calculate_energy_financials(devices)

    assert total == 50000
    assert discount == 3
    assert cost == 145500000


def test_above_discount_threshold():
    devices = [
        {
            "id": "M01",
            "location": "A",
            "old_index": 0,
            "new_index": 60000,
            "status": "Normal"
        }
    ]

    total, discount, cost = calculate_energy_financials(devices)

    assert total == 60000
    assert discount == 3
    assert cost == 174600000