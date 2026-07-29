import pytest

from app.domain.value_objects.slug import Slug


def test_create_valid_slug() -> None:
    slug = Slug("hello-world")

    assert str(slug) == "hello-world"


def test_generate_slug_from_title() -> None:
    slug = Slug.from_title("Hello World From AI")

    assert str(slug) == "hello-world-from-ai"


def test_generate_slug_removes_special_characters() -> None:
    slug = Slug.from_title("AI & Machine Learning!")

    assert str(slug) == "ai-machine-learning"


@pytest.mark.parametrize(
    "value",
    [
        "",
        "Hello World",
        "hello_world",
        "-hello",
        "hello-",
        "hello--world",
    ],
)
def test_invalid_slug_raises_value_error(value: str) -> None:
    with pytest.raises(ValueError):
        Slug(value)
