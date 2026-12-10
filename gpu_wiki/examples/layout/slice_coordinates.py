"""Inspect CuTe-style index forwarding for static integer and tuple shapes on the CPU."""


def coordinate(index, shape=None):
    if isinstance(index, slice):
        if index == slice(None):
            return None
        raise ValueError("partial slice")

    if index is Ellipsis:
        if shape is None:
            raise ValueError("ellipsis needs a shape")
        rank = len(shape) if isinstance(shape, tuple) else 1
        return (None,) * rank

    if not isinstance(index, tuple):
        return index

    positions = [i for i, item in enumerate(index) if item is Ellipsis]
    if len(positions) > 1:
        raise ValueError("multiple ellipses at one level")
    if positions:
        rank = len(coordinate(Ellipsis, shape))
        kept = rank - (len(index) - 1)
        if kept < 0:
            raise ValueError("too many explicit modes around ellipsis")
        at = positions[0]
        index = index[:at] + (None,) * kept + index[at + 1:]

    modes = shape if isinstance(shape, tuple) else ()
    return tuple(coordinate(item, modes[i] if i < len(modes) else None)
                 for i, item in enumerate(index))


class Capture:
    """A receiver that exposes the index or records an assignment without storing a tensor."""

    def __init__(self, shape):
        self.shape = shape
        self.writes = []

    def __getitem__(self, index):
        return coordinate(index, self.shape)

    def __setitem__(self, index, value):
        self.writes.append((coordinate(index, self.shape), value))


def main():
    a = Capture((4, 5))
    b = Capture(((4, 5), 6))
    assert a[:] is None
    assert a[..., 1, 2] == (1, 2)
    assert b[(..., 1), ...] == ((None, 1), None)
    print("get", a[:], a[..., 1, 2], b[(..., 1), ...])

    c = Capture((2, 3, 4))
    c[:, 1, 2] = "first"
    c[0, ..., 2] = "second"
    expected = [((None, 1, 2), "first"), ((0, None, 2), "second")]
    assert c.writes == expected
    print("set", c.writes)

    invalid = [(a, slice(1, 3)), (a, slice(None, None, 1)),
               (a, (Ellipsis, Ellipsis)), (a, (Ellipsis, 0, 1, 2)),
               (Capture(None), Ellipsis)]
    for tensor, index in invalid:
        try:
            tensor[index]
        except ValueError as exc:
            print("reject", index, str(exc))
        else:
            raise AssertionError(index)


if __name__ == "__main__":
    main()
