import pytest

from oss_maintainer_kit.github import parse_owner_repo


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("NousResearch/hermes-agent", ("NousResearch", "hermes-agent")),
        ("https://github.com/NousResearch/hermes-agent", ("NousResearch", "hermes-agent")),
        ("git@github.com:NousResearch/hermes-agent.git", ("NousResearch", "hermes-agent")),
    ],
)
def test_parse_owner_repo(value, expected):
    assert parse_owner_repo(value) == expected


def test_parse_owner_repo_rejects_invalid_value():
    with pytest.raises(ValueError):
        parse_owner_repo("not-enough")
