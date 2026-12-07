def pack_result(func):
    def wrapper(*args):
        res = func(*args)
        return {'result': res, 'status': 'success'}
    return wrapper


@pack_result
def add_num(a, b):
    return a + b


@pack_result
def mul_num(a, b):
    return a * b


@pack_result
def greet(name):
    return f'Привіт, {name}!'


@pack_result
def is_even(n):
    return n % 2 == 0


if __name__ == '__main__':
    print(add_num(2, 3))
    print(mul_num(4, 6))
    print(greet('Оля'))
    print(is_even(7))