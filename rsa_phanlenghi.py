# RSA encryption for "PhanLeNghi" with p=17, q=23, e=5

def letter_to_num(ch):
    ch = ch.lower()
    if 'a' <= ch <= 'z':
        return ord(ch) - ord('a') + 1
    else:
        return None

# Thông điệp cần mã hoá
message = "PhanLeNghi"

# Chuyển chữ cái -> số (A=1,...,Z=26)
m_vals = [letter_to_num(ch) for ch in message if letter_to_num(ch) is not None]

# Tham số RSA
p = 17
q = 23
n = p * q   # n = 391
e = 5

# Mã hoá từng ký tự: c = m^e mod n
cipher_vals = [pow(m, e, n) for m in m_vals]

# In kết quả
print("Message:", message)
print("Numeric plaintext:", m_vals)
print("RSA parameters: n =", n, ", e =", e)
print("Ciphertext:", cipher_vals)
