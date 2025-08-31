def ma_hoa_caesar(van_ban, k):
    k = k % 26   
    ket_qua = ""
    for ch in van_ban:
        if ch.isalpha():
            if ch.isupper():
                ma = ord('A')
            else:
                ma = ord('a')
            ket_qua += chr((ord(ch) - ma + k) % 26 + ma)
        else:
            ket_qua += ch
    return ket_qua


# chạy thử
ban_goc = "NguyenThiMyNhi"
k = 40
ban_ma = ma_hoa_caesar(ban_goc, k)

print("Ban goc:", ban_goc)
print("Ban ma:", ban_ma)
