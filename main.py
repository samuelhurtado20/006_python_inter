def numbers_sum(*args):
    suma = 0
    for i in args:
        suma += i
    print(f"Sum is: {suma}")


def sum_numbers(*args):
    print(f"sum_numbers. args = {args}, type(args) = {type(args)}")
    suma = 0
    for i in args:
        suma += i
    print(f"The sum is: {suma}")


def kwargs_example(**kwargs):
    print(f"kwargs_example. kwargs = {kwargs}, type(kwargs) = {type(kwargs)}")


kwargs_example(a=1, b=2, c="3")
numbers_sum(1, 2, 3)
sum_numbers(1, 2, 3)


# 8501103348584
# candidate created id
# 8501103348584
