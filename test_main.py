from pomodoro import schedule


def test_schedule():
    s = schedule(5)
    assert len(s) == 9 and s[7] == ("Long break", 15) and s[-1] == ("Focus", 25)
