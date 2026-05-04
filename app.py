import os
from dotenv import load_dotenv
# Load environment variables from .env
load_dotenv()
print("Hello from Docker!")
try:
    num = int(input("Enter a number: "))
except ValueError:
    print("Please enter a valid number")
    exit()
if num % 2 == 0:
    print(f"{num} is even.")
else:
    print(f"{num} is odd.")
# Get secret from environment
demo_password = os.getenv("DEMO_PASSWORD")
if demo_password is None:
    print("DEMO_PASSWORD is not set")
else:
    print("Demo password loaded successfully")
