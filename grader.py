from tasks.easy import run_easy
from tasks.medium import run_medium
from tasks.hard import run_hard


def normalize(score, min_score=0, max_score=30):
    return max(0.0, min(1.0, (score - min_score) / (max_score - min_score)))


def grade():
    easy_raw = run_easy()
    medium_raw = run_medium()
    hard_raw = run_hard()

    print("RAW:", easy_raw, medium_raw, hard_raw)

    easy = normalize(easy_raw)
    medium = normalize(medium_raw)
    hard = normalize(hard_raw)

    # weighted towards harder tasks
    final = (
        0.25 * easy +
        0.30 * medium +
        0.45 * hard
    )

    # slight boost curve
    final = final ** 0.85

    return {
        "easy": easy,
        "medium": medium,
        "hard": hard,
        "final": final
    }


if __name__ == "__main__":
    print(grade())