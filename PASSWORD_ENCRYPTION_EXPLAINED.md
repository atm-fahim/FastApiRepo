# Password Encryption/Hashing Explained

## 🔐 Important: Hashing vs Encryption

**Passwords are HASHED, not ENCRYPTED.**

### Key Differences:

| Feature | Encryption | Hashing (What We Use) |
|---------|-----------|----------------------|
| **Reversible?** | Yes - can be decrypted | No - one-way function |
| **Purpose** | Protect data that needs to be read later | Protect passwords that should never be readable |
| **Security** | Requires key management | No key needed |
| **Best For** | Sensitive data (emails, messages) | Passwords, authentication |

## 🔄 How Password Hashing Works

### During Registration (Password Encryption/Hashing)

```
User Input: "password123"
         ↓
    [bcrypt Hash Function]
         ↓
Stored in Database: "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqBWVHxkd0"
```

**Step-by-Step Process:**

1. **User provides password:** `"password123"`
2. **System generates random salt:** A unique random value
3. **System hashes password + salt:** Uses bcrypt algorithm
4. **System stores hash in database:** Only the hash is saved
5. **Original password is discarded:** Never stored anywhere

**Code Flow:**
```python
# In auth_service.py - register() method
hashed_password = get_password_hash(register_data.password)
# Input: "password123"
# Output: "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqBWVHxkd0"
```

### During Login (Password Verification - NOT Decryption)

```
User Input: "password123"
         ↓
    [bcrypt Hash Function]
         ↓
New Hash: "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqBWVHxkd0"
         ↓
    [Compare with Stored Hash]
         ↓
Stored Hash: "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqBWVHxkd0"
         ↓
    Hashes Match? → Login Success ✅
```

**Step-by-Step Process:**

1. **User provides password:** `"password123"`
2. **System retrieves stored hash from database**
3. **System hashes the provided password:** Uses bcrypt with salt from stored hash
4. **System compares hashes:** Checks if new hash matches stored hash
5. **If hashes match:** Authentication succeeds ✅
6. **If hashes don't match:** Authentication fails ❌

**Code Flow:**
```python
# In auth_service.py - authenticate_user() method
if not verify_password(password, user.hashed_password):
    return None  # Authentication failed

# verify_password() does:
# 1. Hash the provided password
# 2. Compare with stored hash
# 3. Return True if they match
```

## 📝 Code Implementation Details

### 1. Password Hashing (Registration)

**File:** `app/core/security.py`
```python
def get_password_hash(password: str) -> str:
    """
    Hash a password using bcrypt (one-way hashing)
    Input: "password123"
    Output: "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqBWVHxkd0"
    """
    return pwd_context.hash(password)
```

**File:** `app/interface/auth_service.py`
```python
def register(self, register_data: UserRegister):
    # Hash the password before storing
    hashed_password = get_password_hash(register_data.password)
    
    # Store only the hash, never the original password
    user_dict = {
        "hashed_password": hashed_password,  # Hash stored here
        # Original password is discarded
    }
```

### 2. Password Verification (Login)

**File:** `app/core/security.py`
```python
def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify password by hashing and comparing (NOT decrypting)
    """
    return pwd_context.verify(plain_password, hashed_password)
```

**File:** `app/interface/auth_service.py`
```python
def authenticate_user(self, email: str, password: str):
    # Get user from database
    user = self.repository.get_by_email(email)
    
    # Verify password by comparing hashes
    if not verify_password(password, user.hashed_password):
        return None  # Password doesn't match
    
    return user  # Authentication successful
```

## 🔒 Security Features

### 1. One-Way Hashing
- **Cannot be reversed:** Even with the hash, you cannot get the original password
- **Even admins can't see passwords:** Only hashes are stored

### 2. Salted Hashes
- **Random salt:** Each password gets a unique random salt
- **Prevents rainbow table attacks:** Same password = different hash each time
- **Example:**
  - User 1 password "password123" → Hash: `$2b$12$abc...`
  - User 2 password "password123" → Hash: `$2b$12$xyz...` (different!)

### 3. Bcrypt Algorithm
- **Slow by design:** Makes brute force attacks impractical
- **Industry standard:** Used by major companies
- **Configurable cost:** Can increase security by making it slower

## 📊 Visual Flow Diagram

### Registration Flow
```
┌─────────────┐
│   User      │
│  Provides   │
│ "password123"│
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│ get_password_hash│
│  (bcrypt hash)   │
└──────┬──────────┘
       │
       ▼
┌──────────────────────────────┐
│  Database                     │
│  hashed_password:             │
│  "$2b$12$LQv3c1yq..."        │
│                               │
│  Original password:           │
│  NOT STORED ❌                │
└──────────────────────────────┘
```

### Login Flow
```
┌─────────────┐
│   User      │
│  Provides   │
│ "password123"│
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│ Hash provided   │
│ password with   │
│ bcrypt          │
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│ Get stored hash │
│ from database   │
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│ Compare hashes  │
│ Match?          │
└──────┬──────────┘
       │
   ┌───┴───┐
   │       │
   ▼       ▼
  Yes     No
   │       │
   ▼       ▼
Success  Fail
```

## 🧪 Example

### Registration
```python
# User registers with password "mypassword123"
register_data = UserRegister(
    name="John",
    email="john@example.com",
    password="mypassword123"  # Plain text
)

# System hashes it
hashed = get_password_hash("mypassword123")
# Result: "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqBWVHxkd0"

# Only hash is stored in database
# Original "mypassword123" is discarded
```

### Login
```python
# User tries to login with "mypassword123"
login_data = UserLogin(
    email="john@example.com",
    password="mypassword123"  # Plain text
)

# System gets stored hash from database
stored_hash = "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqBWVHxkd0"

# System hashes the provided password
# Uses salt from stored_hash
new_hash = hash("mypassword123", salt_from_stored_hash)

# Compare hashes
if new_hash == stored_hash:
    # Login successful ✅
else:
    # Login failed ❌
```

## ⚠️ Important Notes

1. **Passwords are NEVER decrypted** - They are hashed (one-way)
2. **Original passwords cannot be recovered** - Even by system administrators
3. **Each hash is unique** - Same password = different hash (due to salt)
4. **Hashing is fast for verification** - But slow for brute force attacks
5. **Never store plain passwords** - Always hash before storing

## 🔍 Testing Password Hashing

You can test the hashing functions:

```python
from app.core.security import get_password_hash, verify_password

# Hash a password
hashed = get_password_hash("test123")
print(f"Hashed: {hashed}")
# Output: $2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqBWVHxkd0

# Verify the password
is_valid = verify_password("test123", hashed)
print(f"Valid: {is_valid}")  # True

# Wrong password
is_valid = verify_password("wrong", hashed)
print(f"Valid: {is_valid}")  # False
```

## 📚 Summary

- **Registration:** Plain password → bcrypt hash → Store hash in database
- **Login:** Plain password → Hash it → Compare with stored hash
- **Security:** One-way hashing means passwords can never be recovered
- **Best Practice:** Never store plain passwords, always hash them

