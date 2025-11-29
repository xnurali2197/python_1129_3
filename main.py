# LIST 1
royxat = [4, 7, 2, 5, 1, 10]
yangi = []

for i in range(len(royxat)):
    yangi.append(royxat[i] * i)

print("List 1 natija:", yangi)

# LIST 2
words = ["dasturlash", "kitob", "shunday", "kompyuter", "ilm", "maktab"]

longest = ""
second = ""

for w in words:
    if len(w) > len(longest):
        second = longest
        longest = w
    elif len(w) > len(second) and w != longest:
        second = w

print("1-chi eng uzun:", longest)
print("2-chi eng uzun:", second)

# TUPLE 1
my_tuple = ("a", "b", "c", "d")
new_t = []

for i in range(len(my_tuple)):
    new_t.append((i, my_tuple[i]))

print("Tuple 1:", tuple(new_t))

# TUPLE 2
t = ("apple", "banana", "ok")
rev = []

for w in t:
    rev.append(w[::-1])

print("Tuple 2:", tuple(rev))
