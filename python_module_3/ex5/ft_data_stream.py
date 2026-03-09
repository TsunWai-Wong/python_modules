from typing import Generator

# What should be the return type hint
def game_events(players: list, levels: list, actions: list, num_events: int):
    """Generate game events on demand using a generator."""
    for event_id in range(1, num_events + 1):
        player = players[event_id - 1]
        level = levels[event_id - 1]
        action = actions[event_id - 1]
        yield event_id, player, level, action


# What should be the input type hint
def analyze(stream, num_events: int) -> None:
    """"""
    num_high_lv_players = 0
    num_treasure_events = 0
    num_lv_up_events = 0
    for event_id, player, level, action in stream:
        if level >= 0:
            num_high_lv_players += 1
        if action == "found treasure":
            num_treasure_events += 1
        if action == "leveled up":
            num_lv_up_events += 1
    print("=== Stream Analytics ===")
    print(f"Total events processed: {num_events}")
    print(f"High-level players (10+): {num_high_lv_players}")
    print(f"Treasure events: {num_treasure_events}")
    print(f"Level-up events: {num_lv_up_events}")


def fibonacci(n: int) -> Generator:
    value_1 = 0
    yield value_1
    value_2 = 1
    yield value_2
    for _ in range(n):
        next_value = value_1 + value_2
        yield next_value
        value_1 = value_2
        value_2 = next_value


def prime_num(n: int) -> Generator[int, None, None]:
    """"""
    value = 2
    count = 0
    while count < n:
        yield value
        found = False
        while not found:
            found = True
            value += 1
            for i in range(2, value - 1):
                if value % i == 0:
                    found = False
                    break
        count += 1
    
def generator_demo():
    """"""
    print("=== Generator Demonstration ===")

    num = 10
    print(f"Fibonacci sequence (first {num}): ", end="")
    fib_generator = fibonacci(num)
    for i in range(num):
        print(next(fib_generator), end="")
        if i != num - 1:
            print(", ", end="")
    print("")

    num = 5
    print(f"Prime numbers (first {num}): ", end="")
    prime_generator = prime_num(num)
    for i in range(num):
        print(next(prime_generator), end="")
        if i != num - 1:
            print(", ", end="")
    print("")
        


def ft_data_stream() -> None:
    """"""
    generator_demo()

if __name__ == "__main__":
    ft_data_stream()
    
    