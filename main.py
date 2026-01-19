import bcrypt
from typing import Optional

class PasswordHasher:
    """
    A class to hash and verify passwords using bcrypt.
    
    Attributes:
        salt_rounds (int): The number of rounds for the bcrypt algorithm.
    """

    def __init__(self, salt_rounds: int = 12):
        """
        Initialize the password hasher with a specified number of salt rounds.

        Args:
            salt_rounds (int, optional): The number of rounds for the bcrypt algorithm. Defaults to 12.
        """
        self.salt_rounds = salt_rounds

    def hash_password(self, password: str) -> Optional[str]:
        """
        Hash a password using bcrypt.

        Args:
            password (str): The password to be hashed.

        Returns:
            str: The hashed password or None if hashing fails.
        """
        try:
            # Generate a random salt and hash the password
            salt = bcrypt.gensalt(self.salt_rounds)
            return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')
        except Exception as e:
            print(f"Error hashing password: {e}")
            return None

    def verify_password(self, password: str, hashed_password: str) -> bool:
        """
        Verify a password against a hashed password using bcrypt.

        Args:
            password (str): The password to be verified.
            hashed_password (str): The hashed password.

        Returns:
            bool: True if the password matches, False otherwise.
        """
        try:
            # Compare the password with the hashed password
            return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))
        except Exception as e:
            print(f"Error verifying password: {e}")
            return False


if __name__ == "__main__":
    # Example usage
    hasher = PasswordHasher()
    
    # Hash a password
    original_password = "mysecretpassword"
    hashed_password = hasher.hash_password(original_password)
    if hashed_password:
        print(f"Hashed password: {hashed_password}")
    else:
        print("Failed to hash password")

    # Verify the password
    is_valid = hasher.verify_password(original_password, hashed_password)
    print(f"Password valid: {is_valid}")

    # Test with an invalid password
    is_valid = hasher.verify_password("wrongpassword", hashed_password)
    print(f"Password valid (invalid): {is_valid}")