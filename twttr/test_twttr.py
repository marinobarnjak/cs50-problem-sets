from twttr import shorten

def main():
    test_shorten()

def test_shorten():
    assert shorten("marino") == "mrn"
    assert shorten("TWITTER") == "TWTTR"
    assert shorten("150") == "150"
    assert shorten("!!") == "!!"



if __name__ == "__main__":
    main()
