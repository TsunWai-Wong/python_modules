import sys

def ft_score_analytics() -> None:
    """"""
    print("=== Player Score Analytics ===")
    try:
        num_args = len(sys.argv)
        if num_args == 1:
            print("No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...")
            return
        else:
            i = 1
            scores = []
            while i < num_args:
                scores += [int(sys.argv[i])]
                i += 1
            print(f"Scores processed: {scores}")
            print(f"Total players: {len(scores)}")
            print(f"Total score: {sum(scores)}")
            print(f"Average score: {sum(scores) / len(scores)}")
            print(f"High score: {max(scores)}")
            print(f"Low score: {min(scores)}")
            print(f"Score range: {max(scores) - min(scores)}\n")

    except ValueError:
        print("Error: all scores must be numeric values.")


if __name__ == "__init__":
    ft_score_analytics()