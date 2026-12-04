def square(x) -> float:  # return square of `x`
    return x**2


def cube(x) -> float:
    return x**3


def f_2d(point):
    x, y = point
    return x**2 + y**2


def f_multi(point):
    x, y = point
    return x**2 + 3 * x * y + y**2


def saddle(x, y):
    return x**2 - y**2


def bowl(x, y):
    return x**2 + y**2


def biquadratic_equation(point):
    x = point[0]
    return x**4 - 3 * x**2


def f_2d_negative(params):
    x, y = params
    return x**2 - y**2
