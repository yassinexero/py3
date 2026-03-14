from typing import Generator


PLAYERS: list[str] = ["alice", "bob", "charlie", "diana", "eve"]
EVENTS: list[str] = ["killed monster", "found treasure", "leveled up",
                     "completed quest", "died"]


def game_event_stream(
    count: int
) -> Generator[dict[str, object], None, None]:
    for i in range(count):
        player: str = PLAYERS[i % len(PLAYERS)]
        level: int = (i % 20) + 1
        event: str = EVENTS[i % len(EVENTS)]
        yield {"id": i + 1, "player": player, "level": level, "event": event}


def fibonacci_generator(n: int) -> Generator[int, None, None]:
    a: int = 0
    b: int = 1
    count: int = 0
    while count < n:
        yield a
        a, b = b, a + b
        count += 1


def prime_generator(n: int) -> Generator[int, None, None]:
    found: int = 0
    candidate: int = 2
    while found < n:
        is_prime: bool = True
        for divisor in range(2, candidate):
            if candidate % divisor == 0:
                is_prime = False
                break
        if is_prime:
            yield candidate
            found += 1
        candidate += 1


def process_stream(total: int) -> None:
    print(f"Processing {total} game events...")
    print()

    event_count: int = 0
    high_level_count: int = 0
    treasure_count: int = 0
    levelup_count: int = 0

    for event in game_event_stream(total):
        event_count += 1

        if event_count <= 3:
            print(
                f"Event {event['id']}: Player {event['player']}"
                f" (level {event['level']}) {event['event']}"
            )
        elif event_count == 4:
            print("...")

        level: int = int(str(event["level"]))
        if level >= 10:
            high_level_count += 1
        if event["event"] == "found treasure":
            treasure_count += 1
        if event["event"] == "leveled up":
            levelup_count += 1

    print("\n=== Stream Analytics ===")
    print(f"Total events processed: {event_count}")
    print(f"High-level players (10+): {high_level_count}")
    print(f"Treasure events: {treasure_count}")
    print(f"Level-up events: {levelup_count}")
    print("Memory usage: Constant (streaming)")


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")

    process_stream(1000)

    print("\n=== Generator Demonstration ===")

    fibs: list[int] = []
    for num in fibonacci_generator(10):
        fibs.append(num)
    print(f"Fibonacci sequence (first 10): {', '.join(str(n) for n in fibs)}")

    primes: list[int] = []
    for num in prime_generator(5):
        primes.append(num)
    print(f"Prime numbers (first 5): {', '.join(str(n) for n in primes)}")
