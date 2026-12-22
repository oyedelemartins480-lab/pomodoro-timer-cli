"""25 minutes of focus, 5 of rest, and a longer break every fourth round."""
import argparse, time


def schedule(rounds, work=25, rest=5, long_rest=15):
    out = []
    for i in range(1, rounds + 1):
        out.append(("Focus", work))
        if i < rounds:
            out.append(("Long break", long_rest) if i % 4 == 0 else ("Break", rest))
    return out


def countdown(label, minutes):
    end = time.monotonic() + minutes * 60
    while (left := end - time.monotonic()) > 0:
        m, s = divmod(int(left + 0.999), 60)
        print(f"\r{label}: {m:02}:{s:02} ", end="", flush=True)
        time.sleep(min(1, left))
    print(f"\r{label}: done \a")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--rounds", type=int, default=4)
    p.add_argument("--work", type=float, default=25)
    a = p.parse_args()
    try:
        for label, minutes in schedule(a.rounds, a.work):
            countdown(label, minutes)
    except KeyboardInterrupt:
        print("\nstopped")
