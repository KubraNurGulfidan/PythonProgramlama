def sa(stack_a):
    if len(stack_a) >= 2:
        stack_a[0], stack_a[1] = stack_a[1], stack_a[0]
        operations.append("sa")

def sb(stack_b):
    if len(stack_b) >= 2:
        stack_b[0], stack_b[1] = stack_b[1], stack_b[0]
        operations.append("sb")

def pa(stack_a, stack_b):
    if len(stack_b) > 0:
        value = stack_b.pop(0)
        stack_a.insert(0, value)
        operations.append("pa")

def pb(stack_a, stack_b):
    if len(stack_a) > 0:
        value = stack_a.pop(0)
        stack_b.insert(0, value)
        operations.append("pb")

def ra(stack_a):
    if len(stack_a) >= 2:
        value = stack_a.pop(0)
        stack_a.append(value)
        operations.append("ra")

def rb(stack_b):
    if len(stack_b) >= 2:
        value = stack_b.pop(0)
        stack_b.append(value)
        operations.append("rb")


# YARDIMCI FONKSİYONLAR

def is_sorted(stack):
    for i in range(len(stack) - 1):
        if stack[i] > stack[i + 1]:
            return False
    return True

def find_min_index(stack):
    min_index = 0

    for i in range(1, len(stack)):
        if stack[i] < stack[min_index]:
            min_index = i
    return min_index

def has_duplicates(stack):
    if len(stack) != len(set(stack)):
        return True
    return False

# PUSH SWAP SIRALAMA ALGORİTMASI

def push_swap(stack_a, stack_b):

    if is_sorted(stack_a):
        return

    while not is_sorted(stack_a):

        min_index = find_min_index(stack_a)

        if min_index == 1:
            sa(stack_a)

        else:
            for i in range(min_index):
                ra(stack_a)

        pb(stack_a, stack_b)

    while len(stack_b) > 0:
        pa(stack_a, stack_b)


# ANA PROGRAM

stack_a = []
stack_b = []

operations = []

numbers = input("Sayıları giriniz: ").split()

for number in numbers:
    stack_a.append(int(number))


if len(stack_a) == 0:
    print("Hata: En az bir sayı giriniz.")
elif has_duplicates(stack_a):
    print("Hata: Tekrar eden sayılar bulunamaz.")
else:
    print("\nBaşlangıç:")
    print("Stack A:", stack_a)
    print("Stack B:", stack_b)

    push_swap(stack_a, stack_b)

    print("\nİşlemler:")

    if len(operations) == 0:
        print("Herhangi bir işlem yapılmadı.")
    else:
        for operation in operations:
            print(operation)

    print("\nSonuç:")
    print("Stack A:", stack_a)
    print("Stack B:", stack_b)

    print("\nToplam hamle sayısı:", len(operations))

    if is_sorted(stack_a) and len(stack_b) == 0:
        print("Sıralama başarılı!")
    else:
        print("Sıralama başarısız!")
