from lang import *


def test_min(m, n):
    """
    Stores in the variable 'answer' the minimum of 'm' and 'n'

    Examples:
        >>> test_min(3, 4)
        3
        >>> test_min(4, 3)
        3
    """
    env = Env({"m": m, "n": n, "x": m, "zero": 0})
    m_min = Add("answer", "m", "zero")
    n_min = Add("answer", "n", "zero")
    p = Lth("p", "n", "m")
    b = Bt("p", n_min, m_min)
    p.add_next(b)
    interp(p, env)
    return env.get("answer")


def test_fib(n):
    """
    Stores in the variable 'answer' the n-th number of the Fibonacci sequence.

    Examples:
        >>> test_fib(2)
        2
        >>> test_fib(3)
        3
        >>> test_fib(6)
        13
    """
    env = Env({"c": 0, "N": n, "fib0": 0, "fib1": 1, "zero": 0, "one": 1})
    i0 = Lth("p", "c", "N")
    i2 = Add("aux", "fib1", "zero")
    i3 = Add("fib1", "aux", "fib0")
    i4 = Add("fib0", "aux", "zero")
    i5 = Add("c", "c", "one")
    i6 = Add("answer", "fib1", "zero")
    i1 = Bt("p", i2, i6)
    i0.add_next(i1)
    i2.add_next(i3)
    i3.add_next(i4)
    i4.add_next(i5)
    i5.add_next(i0)
    interp(i0, env)
    return env.get("answer")


def test_min3(x, y, z):
    """
    Stores in the variable 'answer' the minimum of 'x', 'y' and 'z'

    Examples:
        >>> test_min3(3, 4, 5)
        3
        >>> test_min3(5, 4, 3)
        3
    """
    # TODO: Implement this method
    env = Env({"x": x, "y": y, "z": z, "zero": 0})

    x_to_min = Add("answer", "x", "zero")
    y_is_min = Lth("y_is_min", "y", "answer")
    y_min = Add("answer", "y", "zero")
    z_is_min = Lth("z_is_min", "z", "answer")

    z_min = Add("answer", "z", "zero")

    b_y = Bt("y_is_min", y_min, z_is_min)
    b_z = Bt("z_is_min", z_min, None)

    x_to_min.add_next(y_is_min)
    y_is_min.add_next(b_y)
    y_min.add_next(z_is_min)
    z_is_min.add_next(b_z)
    z_min.add_next(None)
    interp(x_to_min, env)

    return env.get("answer")


def test_div(m, n):
    """
    Stores in the variable 'answer' the integer division of 'm' and 'n'.

    Examples:
        >>> test_div(30, 4)
        7
        >>> test_div(4, 3)
        1
        >>> test_div(1, 3)
        0
    """
    # TODO: Implement this method
    env = Env({"m": m, "n": n, "Zero": 0, "i": 0, "One": 1})

    i_previous = Add("i_previous", "i", "Zero")
    i_iter = Add("i", "i", "One")

    n_times = Mul("n_times", "n", "i")

    ntimes_m = Lth("ntimes_m", "n_times", "m")

    answer = Add("answer", "i_previous", "Zero")
    b0 = Bt("ntimes_m", i_previous, answer)

    i_previous.add_next(i_iter)
    i_iter.add_next(n_times)
    n_times.add_next(ntimes_m)
    ntimes_m.add_next(b0)

    interp(i_previous, env)
    return env.get("answer")


def test_fact(n):
    """
    Stores in the variable 'answer' the factorial of 'n'.

    Examples:
        >>> test_fact(3)
        6
    """
    # TODO: Implement this method
    env = Env({"n": n, "i": 0, "answer": 1, "One": 1})

    i_iter = Add("i", "i", "One")

    i_n = Lth("i_n", "i", "n")
    b0 = Bt("i_n", i_iter, None)

    answer = Mul("answer", "answer", "i")

    i_n.add_next(b0)
    i_iter.add_next(answer)
    answer.add_next(i_n)

    interp(i_n, env)

    return env.get("answer")
