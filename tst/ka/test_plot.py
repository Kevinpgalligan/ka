from fractions import Fraction

from ka.plot import plot_positions
from ka.types import Array


def test_plot_positions_preserve_representable_integers():
    # This fits in int64 but would be rounded by an unconditional float cast.
    x = 2**53 + 1
    assert int(plot_positions(Array([x]))[0]) == x


def test_plot_positions_convert_object_arrays():
    for x in (Fraction(1, 3), 2**64):
        xs = Array([x])
        positions = plot_positions(xs)
        assert positions.dtype.kind == "f"
        assert list(positions) == [float(x)]
        assert xs[0] == x
