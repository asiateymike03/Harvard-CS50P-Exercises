from twttr import shorten

def test_shorten():
    assert shorten("james") == "jms"
    assert shorten("bond") == "bnd"
    assert shorten("JAMES") == "JMS"
    assert shorten("CS50") == "CS50"
    assert shorten("This is CS50") == "Ths s CS50"