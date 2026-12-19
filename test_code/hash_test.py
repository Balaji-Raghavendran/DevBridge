from werkzeug.security import generate_password_hash, check_password_hash     #werkzeug in-built library in flask, one of the trait of werkzeug is password hashing.

hashed = generate_password_hash("mypassword123")
print(hashed)  #stored as hashed password not the real password. it's one way encryption cannnot decrypted again.

print(check_password_hash(hashed, "mypassword123"))     #checks whether the given password TRUE or FALSE
print(check_password_hash(hashed, "wrongpassword123"))