
import argparse
import random


def score_of(dials, secret):
    return 100 - 2.5 * sum(abs(d - s) for d, s in zip(dials, secret))


def judge(noise, show, seed):
    rng = random.Random(seed)
    secret = [rng.randint(0, 10) for _ in range(4)]
    if show:
        print("SECRET (judge only!):", secret)
    attempt = 0
    print("Enter 4 dial settings (0-10) separated by spaces, e.g.  5 5 5 5      (q to quit)\n")
    while True:
        raw = input(f"Attempt {attempt + 1}: ").strip()
        if raw.lower() in ("q", "quit"):
            print("The secret was:", secret)
            return
        try:
            dials = [int(x) for x in raw.split()]
            assert len(dials) == 4 and all(0 <= d <= 10 for d in dials)
        except (ValueError, AssertionError):
            print("  Need exactly 4 whole numbers between 0 and 10.")
            continue
        attempt += 1
        true_score = score_of(dials, secret)
        if true_score == 100:
            print(f"  *** CRACKED in {attempt} attempts! The secret was {secret} ***")
            return
        shown = true_score + (rng.uniform(-noise, noise) if noise else 0)
        print(f"  Score: {max(0, min(99.9, shown)):.1f} / 100")


def auto(runs=10):
    """The same idea as step 3, on the safe: tweak one dial a little, keep it if the score went up."""
    counts = []
    for r in range(runs):
        rng = random.Random(r)
        secret = [rng.randint(0, 10) for _ in range(4)]
        dials = [rng.randint(0, 10) for _ in range(4)]
        best, attempts = score_of(dials, secret), 1
        while best < 100:
            cand = list(dials)
            i = rng.randrange(4)                      # tweak ONE random dial by 1 step
            cand[i] = min(10, max(0, cand[i] + rng.choice([-1, 1])))
            attempts += 1
            s = score_of(cand, secret)
            if s > best:
                dials, best = cand, s
        counts.append(attempts)
        print(f"Safe {r + 1:2d}: secret {secret} cracked in {attempts} attempts")
    print(f"\nThe machine's average: {sum(counts) / len(counts):.0f} attempts. Beat that!")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--noise", type=float, default=0.0)
    p.add_argument("--show", action="store_true")
    p.add_argument("--auto", action="store_true")
    p.add_argument("--seed", type=int, default=None)
    a = p.parse_args()
    auto() if a.auto else judge(a.noise, a.show, a.seed)
