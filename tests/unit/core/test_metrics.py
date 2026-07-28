import time

from app.core.metrics import Timer


def test_timer() -> None:
    timer = Timer.start()

    time.sleep(0.1)

    assert timer.elapsed_seconds() > 0
