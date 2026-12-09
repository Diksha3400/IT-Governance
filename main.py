def validate_login(username, password):

    if username == "" or password == "":
        return False

    if len(password) < 6:
        return False

    return True
print(validate_login("admin", "admin123"))
print(validate_login("", "admin123"))
print(validate_login("admin", "123"))
# Testing CODEOWNERS review
