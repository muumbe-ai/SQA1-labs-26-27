# Tests generated with an AI coding assistant.
from datetime import timedelta

import pytest
from conftest import login, make_user

from app.extensions import db
from app.models import Booking, utcnow


def test_book_event(client, alice, event):
    login(client, "alice")
    response = client.post(f"/events/{event.id}/book", data={"party_size": "2"})
    assert response.status_code == 302


def test_booking_saved(client, alice, event):
    login(client, "alice")
    client.post(f"/events/{event.id}/book", data={"party_size": "1"})
    assert Booking.query.count() == 1


def test_my_bookings_page_loads(client, alice):
    login(client, "alice")
    assert client.get("/bookings").status_code == 200


def test_cancel_booking(client, alice, event):
    login(client, "alice")
    client.post(f"/events/{event.id}/book", data={"party_size": "1"})
    booking = Booking.query.first()
    response = client.post(f"/bookings/{booking.id}/cancel")
    assert response.status_code == 302


@pytest.mark.parametrize(
    "second_party, expected_total",
    [
        (1, 5),  # carol books 1: 4 + 1 = 5 fills the event, so allowed
        (2, 4),  # carol books 2: 4 + 2 = 6 is too many, so rejected; total stays at 4
    ],
)
def test_bookings_cannot_exceed_capacity(client, alice, bob, event, second_party, expected_total):
    # event fixture has capacity 5: bob takes 4 places, then carol tries to book
    login(client, "bob")
    client.post(f"/events/{event.id}/book", data={"party_size": "4"})
    make_user("carol")
    login(client, "carol")
    client.post(f"/events/{event.id}/book", data={"party_size": str(second_party)})
    assert sum(b.party_size for b in Booking.query.all()) == expected_total


def test_user_cannot_book_the_same_event_twice(client, alice, bob, event):
    # R3: one booking per user per event. There is room for both, so only R3 can reject it
    login(client, "bob")
    client.post(f"/events/{event.id}/book", data={"party_size": "1"})
    response = client.post(
        f"/events/{event.id}/book", data={"party_size": "2"}, follow_redirects=True
    )
    assert b"You already have a booking for this event." in response.data
    assert [b.party_size for b in Booking.query.all()] == [1]


def test_two_users_can_book_the_same_event(client, alice, bob, event):
    for name in ("alice", "bob"):
        login(client, name)
        client.post(f"/events/{event.id}/book", data={"party_size": "1"})
    assert Booking.query.count() == 2


def test_started_event_cannot_be_booked(client, alice, bob, event):
    event.starts_at = utcnow() - timedelta(minutes=1)
    db.session.commit()
    login(client, "bob")
    response = client.post(
        f"/events/{event.id}/book", data={"party_size": "1"}, follow_redirects=True
    )
    assert b"This event has already started." in response.data
    assert Booking.query.count() == 0


def test_event_about_to_start_can_be_booked(client, alice, bob, event):
    event.starts_at = utcnow() + timedelta(minutes=5)
    db.session.commit()
    login(client, "bob")
    client.post(f"/events/{event.id}/book", data={"party_size": "1"})
    assert Booking.query.count() == 1


@pytest.mark.parametrize(
    "party_size, message",
    [
        ("0", b"Please book at least one place."),
        ("-3", b"Please book at least one place."),
        ("5", b"You can book at most 4 places."),
        ("", b"Please enter a number of places."),
        ("abc", b"Please enter a number of places."),
    ],
)
def test_invalid_party_size_is_rejected(client, alice, bob, event, party_size, message):
    client.application.config["PROPAGATE_EXCEPTIONS"] = False  # see a crash as a 500 page
    login(client, "bob")
    response = client.post(
        f"/events/{event.id}/book", data={"party_size": party_size}, follow_redirects=True
    )
    assert response.status_code == 200
    assert message in response.data
    assert Booking.query.count() == 0
