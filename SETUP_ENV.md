# Environment Setup Guide

## Creating .env File

Since `.env` files are typically ignored by git, you need to create your own `.env` file in the project root.

### Option 1: Copy from Example

1. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```
   (On Linux/Mac: `cp .env.example .env`)

2. Edit `.env` and update the values:
   - Set your MySQL password
   - Change `SECRET_KEY` to a secure random string

### Option 2: Create Manually

Create a new file named `.env` in the project root with the following content:

```env
# Application Settings
APP_NAME=FastAPI CRUD Application
APP_VERSION=1.0.0
DEBUG=False

# MySQL Database Configuration
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password_here
DB_NAME=fast_api

# JWT Authentication Configuration
# IMPORTANT: Change SECRET_KEY in production!
# Generate a secure key with: openssl rand -hex 32
SECRET_KEY=your-secret-key-here-generate-with-openssl-rand-hex-32
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## Generating a Secure SECRET_KEY

### Using OpenSSL (Recommended)
```bash
openssl rand -hex 32
```

### Using Python
```python
import secrets
print(secrets.token_hex(32))
```

### Using Online Generator
Visit: https://generate-secret.vercel.app/32

## Environment Variables Explained

### Application Settings
- `APP_NAME` - Application name (optional)
- `APP_VERSION` - Application version (optional)
- `DEBUG` - Enable debug mode (True/False)

### Database Configuration
- `DB_HOST` - MySQL server host (default: localhost)
- `DB_PORT` - MySQL server port (default: 3306)
- `DB_USER` - MySQL username (default: root)
- `DB_PASSWORD` - MySQL password (required)
- `DB_NAME` - Database name (default: fast_api)

### JWT Configuration
- `SECRET_KEY` - Secret key for JWT token signing (REQUIRED - change in production!)
- `ALGORITHM` - JWT algorithm (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES` - Token expiration time in minutes (default: 30)

## Important Notes

1. **Never commit `.env` file to git** - It contains sensitive information
2. **Change SECRET_KEY in production** - Use a strong, random key
3. **Keep SECRET_KEY secure** - Anyone with this key can generate valid tokens
4. **Use different keys for different environments** - Dev, staging, production

## Verification

After creating `.env`, verify it's being loaded:

```python
from app.config.settings import settings
print(f"Database: {settings.DB_NAME}")
print(f"Secret Key Set: {bool(settings.SECRET_KEY)}")
```

## Troubleshooting

### Settings not loading?
- Ensure `.env` file is in the project root (same directory as `app/`)
- Check file name is exactly `.env` (not `.env.txt` or `env`)
- Verify no syntax errors in `.env` file
- Restart the application after creating/modifying `.env`

### Database connection errors?
- Verify MySQL is running
- Check database credentials in `.env`
- Ensure database `fast_api` exists
- Test connection: `mysql -u root -p -h localhost`

### JWT authentication not working?
- Verify `SECRET_KEY` is set in `.env`
- Check `SECRET_KEY` is not the default placeholder value
- Ensure token is included in Authorization header

