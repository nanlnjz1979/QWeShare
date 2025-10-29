import qweshare


def test_share_default_public():
    assert qweshare.share("x") == "Shared 'x' to public"


def test_share_specific_target():
    assert qweshare.share("你好世界", "friends") == "Shared '你好世界' to friends"


def test_version():
    assert qweshare.__version__ == "0.1.0"