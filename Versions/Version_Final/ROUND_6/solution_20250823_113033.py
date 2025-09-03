n = 9
alphabet = "abcdefghijklmnopqrstuvwxyz"
k = (n + 1) // 2
first_half = "".join(alphabet[i % 26] for i in range(k))
palindrome = first_half + first_half[:n // 2][::-1]
print(palindrome)