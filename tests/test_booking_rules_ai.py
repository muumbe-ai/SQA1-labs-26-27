"""AI-suggested tests for the booking rules, checked against R1 and R2."""

import pytest

from app.booking_rules import booking_error, places_remaining


@pytest.mark.parametrize(
    "capacity, party_sizes, expected",
    [
        (5, [], 5),  # no bookings yet
        (5, [4, 1], 0),  # exactly full
        (5, [4, 2], -1),  # already overbooked, as the draft allowed
    ],
)
def test_places_remaining_at_the_edges(capacity, party_sizes, expected):
    assert places_remaining(capacity, party_sizes) == expected


def test_overbooked_event_rejects_new_bookings():
    assert booking_error(5, [4, 2], 1) == "Sorry, there are not enough places left."


def test_party_limit_is_reported_before_capacity():
    # 5 places breaks both rules: the user should hear about the limit of 4 first
    assert booking_error(2, [], 5) == "You can book at most 4 places."


def test_negative_party_size_is_rejected_when_full():
    assert booking_error(5, [5], -3) == "Please book at least one place."
