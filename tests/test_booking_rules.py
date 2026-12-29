import pytest

from app.booking_rules import booking_error, places_remaining

NOT_ENOUGH = "Sorry, there are not enough places left."
TOO_FEW = "Please book at least one place."


def test_places_remaining():
    assert places_remaining(10, [2, 3]) == 5


@pytest.mark.parametrize(
    "party_size, expected",
    [
        (0, TOO_FEW),
        (1, None),
        (4, None),
        (5, "You can book at most 4 places."),
    ],
)
def test_party_size_limits(party_size, expected):
    assert booking_error(10, [], party_size) == expected


@pytest.mark.parametrize(
    "party_size, expected",
    [
        (2, None),  # 3 + 2 = 5: exactly full
        (3, NOT_ENOUGH),  # 3 + 3 = 6: one over
    ],
)
def test_capacity_limit(party_size, expected):
    assert booking_error(5, [3], party_size) == expected


@pytest.mark.parametrize(
    "party_size, expected",
    [
        (2, None),
        (3, "You can book at most 2 places."),
    ],
)
def test_max_party_can_be_changed(party_size, expected):
    assert booking_error(10, [], party_size, max_party=2) == expected
