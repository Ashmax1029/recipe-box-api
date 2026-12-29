from werkzeug.security import generate_password_hash, check_password_hash

def hash_password(plaintext_password: str) -> str:
    return generate_password_hash(plaintext_password, method="pbkdf2:sha256")

def verify_password(stored_hash: str, candidate_password: str) -> bool:
    return check_password_hash(stored_hash, candidate_password)

if __name__ == "__main__":
    # quick manual test
    password = "example-password-123"
    stored_hash = hash_password(password)

    print("Stored hash:", stored_hash)
    print("Correct candidate:", verify_password(stored_hash, "example-password-123"))
    print("Wrong candidate:  ", verify_password(stored_hash, "not-the-password"))


if __name__ == "__main__":
    # quick manual test
    password = "example-password-123"
    stored_hash = hash_password(password)

    print("Stored hash:", stored_hash)
    print("Correct candidate:", verify_password(stored_hash, "example-password-123"))
    print("Wrong candidate:  ", verify_password(stored_hash, "not-the-password"))
