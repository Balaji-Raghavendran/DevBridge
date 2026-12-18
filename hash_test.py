from werkzeug.security import generate_password_hash, check_password_hash

hashed = generate_password_hash("mypassword123")
print(hashed)

print(check_password_hash(hashed, "mypassword123"))
print(check_password_hash(hashed, "wrongpassword123"))