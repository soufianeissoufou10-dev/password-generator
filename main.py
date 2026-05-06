import random
import string

chars = string.ascii_letters + string.digits
size = 12
password = ''.join(random.choice(chars) for _ in range(size))
print(password)
