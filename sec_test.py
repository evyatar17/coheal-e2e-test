import sqlite3
import hashlib
import subprocess

# 1. חשיפת סודות (Hardcoded Secret)
API_SECRET_KEY = "sk_live_51N9x8K2eZvKYlo2C987654321"

def get_user_data(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    
    # 2. פרצת SQL Injection קלאסית (שרשור מחרוזות במקום פרמטרים)
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    user = cursor.fetchone()
    
    # 3. דליפת משאבים: החיבור למסד הנתונים לא נסגר (חסר with או conn.close)
    return user

def hash_password(password):
    # 4. שימוש באלגוריתם הצפנה חלש ומיושן (MD5) ללא Salt
    return hashlib.md5(password.encode()).hexdigest()

def ping_server(host):
    # 5. פרצת Command Injection חמורה (shell=True עם קלט לא מסונן)
    output = subprocess.check_output(f"ping -c 1 {host}", shell=True)
    return output

def calculate_discount(prices, discount_percent):
    # 6. באג לוגי / חריגה: אין בדיקה אם הרשימה ריקה (DivisionByZero) או אם ההנחה תקינה
    total = sum(prices)
    average = total / len(prices)
    
    unused_variable = "test" # 7. משתנה מיותר שלא נמצא בשימוש
    return total - (total * (discount_percent / 100))
