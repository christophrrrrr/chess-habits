import pytest

from app.chesscom import ChessComClient, ChessComNotFound
from app.config import get_settings


@pytest.mark.parametrize("username", ["../admin", "a/b", "x?y=1", "ab", "a" * 65, "name@host"])
def test_client_refuses_anything_but_a_plain_username(chesscom, username):
    # Defence in depth for CodeQL py/partial-ssrf: the request schema already checks the
    # username, and the client checks it again before it becomes part of a URL.
    client = ChessComClient(get_settings())
    with pytest.raises(ChessComNotFound):
        client.get_profile(username)
    with pytest.raises(ChessComNotFound):
        client.list_archive_months(username)
    assert not chesscom.calls


def test_client_refuses_a_malformed_month(chesscom):
    client = ChessComClient(get_settings())
    with pytest.raises(ChessComNotFound):
        client.get_month_games("chrisaxm", "2026-13/../x")
    assert not chesscom.calls


def test_client_lowercases_a_valid_username(chesscom):
    chesscom.get("/player/chrisaxm").respond(200, json={"username": "chrisaxm"})
    assert ChessComClient(get_settings()).get_profile("ChrisAxm")["username"] == "chrisaxm"
