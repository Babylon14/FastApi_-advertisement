import bcrypt


def hash_password(password: str) -> str:
    """Хэширование пароля"""
    password_hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    return password_hashed.decode()


def check_password(password: str, password_hashed: str) -> bool:
    """Проверка/сравнение пароля"""
    return bcrypt.checkpw(password.encode(), password_hashed.encode())












