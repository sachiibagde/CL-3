import xmlrpc.client

# Connect to server
proxy = xmlrpc.client.ServerProxy("http://localhost:8000/")

# Input from user
n = int(input("Enter a number: "))

# Call remote method
result = proxy.factorial(n)

# Display result
print("Factorial:", result)