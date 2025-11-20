# Quick Start - Environment Setup

## Create .env File

**Windows (PowerShell):**
```powershell
Copy-Item .env.example .env
# Then edit .env with your settings
```

**Windows (CMD):**
```cmd
copy .env.example .env
```

**Linux/Mac:**
```bash
cp .env.example .env
```

## Minimum Required Settings

Edit `.env` and set at minimum:

```env
DB_PASSWORD=your_mysql_password
SECRET_KEY=generate-a-secure-key-here
```

## Generate SECRET_KEY

**Windows (PowerShell):**
```powershell
[Convert]::ToBase64String((1..32 | ForEach-Object { Get-Random -Maximum 256 }))
```

**Linux/Mac:**
```bash
openssl rand -hex 32
```

**Python:**
```python
import secrets
print(secrets.token_hex(32))
```

## Test Configuration

After creating `.env`, start the server:
```bash
uvicorn app.main:app --reload
```

If you see "Application started successfully!" - your `.env` is working!

