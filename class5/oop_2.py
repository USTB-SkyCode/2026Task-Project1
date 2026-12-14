class No:
    def __bool__(self):
        return False

    def __eq__(self, other):
        return True


if No():
    print(1)

if No() is False:
    print(2)

if No.__eq__(False):
    print(3)
