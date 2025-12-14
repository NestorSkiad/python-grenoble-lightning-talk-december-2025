import random
import string

for i in range(100000):
    first_name = ''.join(random.choice(string.ascii_letters) for _ in range(18))
    last_name = ''.join(random.choice(string.ascii_letters) for _ in range(18))
    email = ''.join(
        [random.choice(string.ascii_letters) for _ in range(18)] + ['@'] + [random.choice(string.ascii_letters) for _ in
                                                                            range(5)] + ['.com'])
    date_str = '-'.join(
        map(lambda x: str(x), [random.randint(1900, 1999), random.randint(1, 12), random.randint(1, 28)]))

    children = random.randint(0, 20)
    ssn = random.randint(10**8, (10**9) - 1)
    father_ugly = random.randint(0, 1)
    mother_ugly = random.randint(0, 1)


    print(f"{i},{first_name},{last_name},{email},{date_str},{children},{ssn},{father_ugly},{mother_ugly}")
