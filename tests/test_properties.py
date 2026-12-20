from hypothesis import given
from hypothesis import strategies as st

from common.puzzles import load

polymer = load(2018, 5)
fft = load(2019, 16)
shuffle = load(2019, 22)


@given(st.text(alphabet="abcABC", max_size=100))
def test_reaction_is_idempotent(data: str):
    reduced = polymer.react(data)
    assert polymer.react(reduced) == reduced


@given(st.lists(st.integers(0, 9), min_size=1, max_size=40))
def test_fft_matches_naive(signal: list[int]):
    pattern = (0, 1, 0, -1)
    expected = [
        abs(
            sum(
                value * pattern[((i + 1) // width) % 4]
                for i, value in enumerate(signal)
            )
        )
        % 10
        for width in range(1, len(signal) + 1)
    ]
    assert fft.fft_phase(signal) == expected


@given(st.lists(st.integers(-20, 20), max_size=20), st.integers(0, 10))
def test_affine_shuffle(cuts: list[int], repeats: int):
    size = 11
    instructions = [
        instruction
        for cut in cuts
        for instruction in (
            f"cut {cut}",
            "deal into new stack",
            "deal with increment 3",
        )
    ]
    transform = shuffle.repeat_shuffle(
        shuffle.shuffle_transform(instructions, size), repeats, size
    )
    deck = list(range(size))
    for _ in range(repeats):
        for cut in cuts:
            offset = cut % size
            deck = deck[offset:] + deck[:offset]
            deck.reverse()
            dealt = deck.copy()
            for i, card in enumerate(deck):
                dealt[i * 3 % size] = card
            deck = dealt
    for i, card in enumerate(deck):
        assert shuffle.card_position(card, transform, size) == i
        assert shuffle.card_at_position(i, transform, size) == card


directions = load(2019, 10)
reactions = load(2019, 14)
bugs = load(2019, 24)
knot = load(2017, 10)


@given(st.integers(-100, 100), st.integers(-100, 100), st.integers(1, 100))
def test_normalised_direction(x: int, y: int, scale: int):
    if x or y:
        assert directions.direction((0, 0), (x, y)) == directions.direction(
            (0, 0), (x * scale, y * scale)
        )


@given(st.integers(1, 50), st.integers(1, 50), st.integers(0, 100))
def test_ore_monotonic(batch: int, cost: int, fuel: int):
    recipes = reactions.parse_reactions(f"{cost} ORE => {batch} A\n3 A => 1 FUEL")
    assert reactions.ore_required(recipes, fuel) <= reactions.ore_required(
        recipes, fuel + 1
    )


@given(st.integers(0, (1 << 25) - 1))
def test_bitmask_evolution(layout: int):
    occupied = {(i % 5, i // 5) for i in range(25) if layout & (1 << i)}
    expected = 0
    for y in range(5):
        for x in range(5):
            count = sum(
                (x + dx, y + dy) in occupied
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))
            )
            if count == 1 or (count == 2 and (x, y) not in occupied):
                expected |= 1 << (y * 5 + x)
    assert bugs.evolve(layout) == expected


@given(st.lists(st.integers(0, 16), max_size=40))
def test_circular_reversal_preserves_permutation(lengths: list[int]):
    assert sorted(knot.sparse_hash(lengths, size=16)) == list(range(16))
