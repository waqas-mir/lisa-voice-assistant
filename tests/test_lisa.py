import json

import pytest

from lisa import commands, config, music
from lisa.ai import AIError
from lisa.speech import is_wake_word

LIB = {"stealth": "http://a", "skyfall": "http://b"}


class FakeAI:
    def __init__(self, reply="hi", fail=False):
        self.reply, self.fail = reply, fail

    def ask(self, prompt):
        if self.fail:
            raise AIError("AI down")
        return self.reply


@pytest.fixture
def setup(monkeypatch):
    opened, said = [], []
    monkeypatch.setattr(commands.webbrowser, "open", opened.append)
    monkeypatch.setattr(music, "load_library", lambda p: dict(LIB))
    return opened, said


def router(said, ai=None):
    return commands.CommandRouter(said.append, ai or FakeAI())


def test_wake_word_variants():
    assert is_wake_word("Lisa")
    assert is_wake_word("hey Lisa.")
    assert not is_wake_word("hello there")


def test_open_known_site(setup):
    opened, said = setup
    router(said).handle("Open YouTube")
    assert opened == [config.SITES["youtube"]]


def test_open_unknown_site(setup):
    opened, said = setup
    router(said).handle("open narnia")
    assert opened == [] and "narnia" in said[0]


def test_play_exact_and_multiword(setup):
    opened, said = setup
    r = router(said)
    r.handle("play skyfall")
    r.handle("play stealth mode")
    assert opened == ["http://b", "http://a"]


def test_play_missing(setup):
    opened, said = setup
    router(said).handle("play zzzzqqq")
    assert opened == [] and "couldn't find" in said[0]


def test_ai_fallback_and_error(setup):
    _, said = setup
    router(said, FakeAI("answer")).handle("what is coding")
    router(said, FakeAI(fail=True)).handle("what is coding")
    assert said == ["answer", "AI down"]


def test_news_without_key(setup, monkeypatch):
    _, said = setup
    monkeypatch.setattr(config, "NEWS_API_KEY", "")
    router(said).handle("what's the news")
    assert "key" in said[0].lower()


def test_load_library_bad_path(tmp_path):
    assert music.load_library(tmp_path / "nope.json") == {}
    bad = tmp_path / "bad.json"
    bad.write_text("{oops")
    assert music.load_library(bad) == {}
    good = tmp_path / "g.json"
    good.write_text(json.dumps({"A": "u"}))
    assert music.load_library(good) == {"a": "u"}
