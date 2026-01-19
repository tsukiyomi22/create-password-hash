**Create Password Hash**
=======================

A Python library for securely hashing passwords using bcrypt.

**Features:**

* Hashes passwords using the bcrypt algorithm
* Verifies hashed passwords against a salt value
* Generates salt values for optimal security
* Compatible with Python 3.6+

**Installation:**

```bash
pip install -r requirements.txt
```

**Usage Examples:**

### Hashing a password

```python
import create_password_hash as hashlib

password = "mysecretpassword"
hashed_password = hashlib.hash(password)
print(hashed_password)  # Output: $2b$12$...hashvalue...
```

### Verifying a hashed password

```python
import create_password_hash as hashlib

password = "mysecretpassword"
salt_value = "$2b$12$..."
hashed_password = hashlib.hash(password, salt=salt_value)
print(hashed_password == True)  # Output: True if the password is correct, False otherwise
```

**API Documentation:**

Refer to the [bcrypt documentation](https://pythonhosted.org/bcrypt/) for detailed information on how to use this library.

**License:**

MIT License. See LICENSE file for details.