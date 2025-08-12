import sqlite3

def get_user_data(username):
    """
    This function is vulnerable to SQL injection.
    It constructs a SQL query by directly concatenating user input.
    """
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    # Vulnerable line: Directly concatenating user input into the SQL query
    query = "SELECT * FROM users WHERE username = '" + username + "'"

    try:
        cursor.execute(query)
        user = cursor.fetchone()
        return user
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return None
    finally:
        conn.close()

# Example of how the function might be called
if __name__ == "__main__":
    # A normal call
    user_data = get_user_data("alice")
    if user_data:
        print(f"Found user: {user_data}")
    else:
        print("User not found.")

    # A malicious call that could exploit the vulnerability
    malicious_input = "' OR 1=1 --"
    print(f"\nAttempting a malicious login with input: {malicious_input}")
    malicious_user_data = get_user_data(malicious_input)
    if malicious_user_data:
        print("Malicious login successful!")
    else:
        print("Malicious login failed.")
