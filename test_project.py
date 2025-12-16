from project import extract_youtube_id, get_all_comments, count_mentions


def test_extract_youtube_id():
    assert (
        extract_youtube_id("https://www.youtube.com/watch?v=K5KVEU3aaeQ&t=17s")
        == "K5KVEU3aaeQ&t=17s"
    )
    assert (
        extract_youtube_id("https://www.youtube.com/watch?v=_uQrJ0TkZlc&t=229s")
        == "_uQrJ0TkZlc&t=229s"
    )
