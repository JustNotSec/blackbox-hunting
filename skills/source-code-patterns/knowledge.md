# Source Code Security Patterns

## Injection Vulnerabilities

### SQL Injection Patterns
```python
# VULNERABLE
query = "SELECT * FROM users WHERE id = " + user_input
cursor.execute(f"SELECT * FROM users WHERE name = '{name}'")

# SAFE
cursor.execute("SELECT * FROM users WHERE id = %s", (user_input,))
```

```php
// VULNERABLE
$query = "SELECT * FROM users WHERE id = " . $_GET['id'];
$result = mysqli_query($conn, "SELECT * FROM users WHERE name = '$_POST[name]'");

// SAFE
$stmt = $conn->prepare("SELECT * FROM users WHERE id = ?");
$stmt->bind_param("i", $_GET['id']);
```

### Command Injection
```python
# VULNERABLE
os.system("ping " + user_input)
subprocess.call("ls " + directory, shell=True)

# SAFE
subprocess.run(["ping", user_input])  # No shell=True
```

```php
// VULNERABLE
system("ping " . $_GET['host']);
exec("nslookup " . $input);

// SAFE - use escapeshellarg
system("ping " . escapeshellarg($_GET['host']));
```

### XSS Patterns
```python
# VULNERABLE (Flask)
return "<h1>" + user_input + "</h1>"

# SAFE
return render_template("page.html", data=user_input)  # Auto-escaped
```

```php
// VULNERABLE
echo "<p>" . $_GET['name'] . "</p>";

// SAFE
echo "<p>" . htmlspecialchars($_GET['name'], ENT_QUOTES, 'UTF-8') . "</p>";
```

## Authentication Issues

### Hardcoded Credentials
```python
# VULNERABLE
password = "admin123"
api_key = "sk_live_xxx"
db_password = "root:toor"
```

### Weak Comparisons (PHP)
```php
// VULNERABLE - type juggling
if ($token == "0") { /* bypass */ }
if (md5($input) == "0e12345") { /* magic hash */ }
if (strcmp($password, $_POST['pass']) == 0) { /* array bypass */ }

// SAFE
if ($token === "0") { /* strict comparison */ }
if (hash_equals($stored, $input)) { /* timing-safe */ }
```

### JWT Issues
```python
# VULNERABLE - algorithm confusion
jwt.decode(token, algorithms=["HS256", "none"])

# VULNERABLE - weak secret
jwt.encode(payload, "secret", algorithm="HS256")

# SAFE
jwt.decode(token, key, algorithms=["RS256"])
```

## File Operations

### Path Traversal
```python
# VULNERABLE
file_path = "/uploads/" + filename
open(request.args.get('file'))

# SAFE
import os
safe_path = os.path.realpath(os.path.join('/uploads', filename))
if not safe_path.startswith('/uploads'):
    abort(403)
```

### Unrestricted Upload
```python
# VULNERABLE - no extension check
file.save(os.path.join(UPLOAD_DIR, file.filename))

# SAFE
ALLOWED = {'png', 'jpg', 'gif'}
ext = file.filename.rsplit('.', 1)[1].lower()
if ext not in ALLOWED:
    abort(400)
```

## Information Disclosure

### Debug Mode
```python
# VULNERABLE
app.run(debug=True)  # Flask debug in production
DEBUG = True  # Django

# Error messages
except Exception as e:
    return str(e)  # Leaks internals
```

### Sensitive Data in Logs
```python
# VULNERABLE
logger.info(f"User login: {username}:{password}")
logger.debug(f"API response: {response.text}")  # May contain secrets
```

## Deserialization

### Python Pickle
```python
# VULNERABLE
data = pickle.loads(user_input)

# SAFE
data = json.loads(user_input)
```

### PHP Unserialize
```php
// VULNERABLE
$obj = unserialize($_COOKIE['data']);

// SAFE
$obj = json_decode($_COOKIE['data']);
```

## SSRF Patterns
```python
# VULNERABLE
requests.get(user_provided_url)

# SAFE - validate URL
from urllib.parse import urlparse
parsed = urlparse(url)
if parsed.hostname in ALLOWED_HOSTS:
    requests.get(url)
```
