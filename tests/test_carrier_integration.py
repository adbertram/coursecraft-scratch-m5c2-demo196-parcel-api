from parcel.carriers import book_pickup


def test_book_pickup_returns_confirmation():
    confirmation = book_pickup("PCL-1001")
    assert confirmation.startswith("PICKUP-")
