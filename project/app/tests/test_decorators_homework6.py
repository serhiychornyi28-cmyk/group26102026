from decorators.decorators_homework6 import add_num, mul_num, greet, is_even


def test_add_num():
    assert add_num(2, 3) == {'result': 5, 'status': 'success'}


def test_mul_num():
    assert mul_num(4, 6) == {'result': 24, 'status': 'success'}


def test_greet():
    assert greet('Оля') == {'result': 'Привіт, Оля!', 'status': 'success'}


def test_is_even():
    assert is_even(7) == {'result': False, 'status': 'success'}

