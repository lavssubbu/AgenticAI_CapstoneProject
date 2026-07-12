# OWASP Top 10 Security Vulnerabilities Reference

## Overview
The OWASP (Open Web Application Security Project) Top 10 is the most widely referenced web application security standard. Each entry includes code-level examples, detection patterns, and remediation guidance.

---

## A01: Broken Access Control

### Description
Users can act outside their intended permissions — accessing other users' data, admin functions, or restricted resources.

### Vulnerable Code Pattern
```python
# BUG: User can access any account by manipulating the ID
@app.route('/account/<int:account_id>')
def get_account(account_id):
    return db.query(f"SELECT * FROM accounts WHERE id = {account_id}")
    # Missing: Check if current_user.id == account_id
```

### Secure Code
```python
@app.route('/account/<int:account_id>')
@login_required
def get_account(account_id):
    if current_user.id != account_id and not current_user.is_admin:
        abort(403)
    return db.query("SELECT * FROM accounts WHERE id = ?", [account_id])
```

### Detection Signals
- Hardcoded role checks missing
- User ID from URL parameter used without ownership check
- Direct object references without authorization check
- Missing `@login_required` or equivalent decorator

---

## A02: Cryptographic Failures

### Description
Sensitive data exposed due to weak/missing encryption or poor cryptographic practices.

### Vulnerable Patterns
```python
# BUG: MD5 for password hashing
import hashlib
password_hash = hashlib.md5(password.encode()).hexdigest()  # INSECURE

# BUG: Hardcoded secret key
SECRET_KEY = "mysecretkey123"  # INSECURE

# BUG: HTTP instead of HTTPS for sensitive data
requests.get("http://api.example.com/userdata")  # INSECURE
```

### Secure Code
```python
import bcrypt
# Use bcrypt for password hashing
password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

# Use environment variables for secrets
import os
SECRET_KEY = os.environ.get('SECRET_KEY')
```

### Detection Signals
- `md5`, `sha1` used for password hashing
- Hardcoded passwords, keys, or tokens in source
- HTTP URLs for authentication endpoints
- Unencrypted storage of sensitive fields

---

## A03: Injection

### Description
Untrusted data sent to an interpreter as part of a command or query.

### SQL Injection
```python
# BUG: String concatenation in SQL query
def login(username, password):
    query = f"SELECT * FROM users WHERE name='{username}' AND pass='{password}'"
    # Payload: username = "' OR '1'='1" bypasses authentication

# SECURE: Parameterized query
def login(username, password):
    query = "SELECT * FROM users WHERE name=? AND pass=?"
    return db.execute(query, [username, password])
```

### Command Injection
```python
# BUG: User input in shell command
import os
def ping_host(host):
    os.system(f"ping {host}")  # host = "localhost; rm -rf /"

# SECURE:
import subprocess
def ping_host(host):
    subprocess.run(["ping", host], shell=False, timeout=5)
```

### LDAP Injection
- User input not sanitized in LDAP filter strings
- Fix: Use LDAP escaping functions

### Detection Signals
- f-strings or `%` formatting in SQL queries
- `os.system()` or `subprocess.run(shell=True)` with user input
- `eval()` on user-controlled input
- XML/XPath constructed with string concatenation

---

## A04: Insecure Design

### Description
Fundamental security design flaws — missing security controls in the architecture.

### Examples
- No rate limiting on login (allows brute force)
- No multi-factor authentication for sensitive operations
- Trusting client-provided data for security decisions
- Storing sensitive data that shouldn't be stored

---

## A05: Security Misconfiguration

### Description
Insecure default configurations, missing patches, unnecessary features enabled.

### Code Patterns
```python
# BUG: Debug mode enabled in production
app.run(debug=True)   # Exposes stack traces

# BUG: Verbose error messages
except Exception as e:
    return jsonify({"error": str(e), "traceback": traceback.format_exc()})

# BUG: Default credentials
admin_user = "admin"
admin_pass = "admin"  # Never change default
```

---

## A06: Vulnerable and Outdated Components

### Description
Using components (libraries, frameworks) with known vulnerabilities.

### Detection
- `requirements.txt` or `package.json` with pinned old versions
- Dependencies with CVEs in NVD database
- Use of deprecated APIs

### Tools: `safety` (Python), `npm audit`, `dependabot`, OWASP Dependency Check

---

## A07: Identification and Authentication Failures

### Description
Weaknesses in authentication and session management.

### Vulnerable Patterns
```python
# BUG: Weak session token
session_token = str(random.random())  # Not cryptographically secure

# BUG: No account lockout
def login(username, password):
    user = db.find_user(username)
    if user.password == password:   # No lockout after N failed attempts
        return create_session(user)

# BUG: Session ID in URL
return redirect(f"/dashboard?session={session_id}")  # Logged in URLs
```

### Secure Patterns
```python
import secrets
session_token = secrets.token_urlsafe(32)  # Cryptographically secure
```

---

## A08: Software and Data Integrity Failures

### Description
Code and infrastructure not protected against integrity violations.

### Examples
- Deserializing untrusted data without validation
- Auto-update mechanisms without integrity checks
- Insecure CI/CD pipeline with untrusted plugins

### Vulnerable Code
```python
import pickle
# BUG: Deserializing untrusted data
obj = pickle.loads(user_provided_data)  # Arbitrary code execution
```

---

## A09: Security Logging and Monitoring Failures

### Description
Insufficient logging makes breaches go undetected.

### Missing Patterns
```python
def login(username, password):
    if not authenticate(username, password):
        # BUG: No logging of failed login attempt
        return "Invalid credentials"

# CORRECT:
def login(username, password):
    if not authenticate(username, password):
        logger.warning(f"Failed login attempt for user: {username} from IP: {request.remote_addr}")
        return "Invalid credentials"
```

---

## A10: Server-Side Request Forgery (SSRF)

### Description
Server makes HTTP requests to attacker-controlled URLs, potentially accessing internal services.

### Vulnerable Code
```python
# BUG: SSRF — user controls the URL the server fetches
@app.route('/fetch')
def fetch():
    url = request.args.get('url')
    response = requests.get(url)  # User can point to http://169.254.169.254/latest/meta-data/
    return response.text
```

### Secure Code
```python
from urllib.parse import urlparse

ALLOWED_DOMAINS = {'api.trusted.com', 'data.trusted.com'}

def fetch_safe(url):
    parsed = urlparse(url)
    if parsed.netloc not in ALLOWED_DOMAINS:
        raise ValueError("Domain not allowed")
    return requests.get(url, timeout=5)
```

---

## Quick Detection Checklist

| Vulnerability | Primary Detection Signal |
|---------------|------------------------|
| Broken Access Control | Missing owner check before data access |
| Crypto Failure | md5/sha1 for passwords; hardcoded keys |
| Injection | String concat in SQL/shell/LDAP |
| Insecure Design | No rate limiting; no MFA |
| Misconfiguration | `debug=True`; verbose errors |
| Outdated Components | Old `requirements.txt` versions |
| Auth Failures | Weak tokens; no lockout |
| Integrity Failures | `pickle.loads(user_data)` |
| Logging Failures | No log on auth failure |
| SSRF | `requests.get(user_url)` |
