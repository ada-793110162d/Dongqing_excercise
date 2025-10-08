"""Small snippet to raise an IndexError."""

def index_error():
    lst = list('foobar')
    print(lst[len(lst)])

index_error()
