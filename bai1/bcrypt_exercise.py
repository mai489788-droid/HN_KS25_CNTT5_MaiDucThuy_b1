import bcrypt
def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
def verify_password(plain_password, hashed_password):
    return bcrypt.checkpw(
        plain_password.encode(),
        hashed_password.encode()
    )

password = "Rikkei@123"
hashed_password = hash_password(password)
print(hashed_password)
print(verify_password("Rikkei@123", hashed_password))
print(verify_password("Rikkei@456", hashed_password))


'''
1: Nếu database bị lộ hoặc bị hacker truy cập, mật khẩu lưu dạng văn bản sẽ bị đọc và sử dụng ngay.
2: Vì Bcrypt sử dụng Salt ngẫu nhiên mỗi lần băm.
3: Salt giúp mỗi mật khẩu có một hash khác nhau, từ đó chống việc dùng Rainbow Table để dò ngược mật khẩu.
'''