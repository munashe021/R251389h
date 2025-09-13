#QUESTION
def classify_number():
    while True:
        user_input = input("Enter an integer: ")
        try:
            number = int(user_input)
            break
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"

result = classify_number()
print(result)

#QUESTION 2
def calculate_average(*args):
    """Calculates the average of a variable number of input arguments.

    Args:
        *args: A variable number of numerical arguments.

    Returns:
        float: The average of the input numbers.
        Returns 0 if no arguments are provided.
        Raises TypeError if any argument is not a number.

    Raises:
        TypeError: If any of the input arguments are not numbers.
    """
    if not args:
        return 0

    for arg in args:
        if not isinstance(arg, (int, float)):
            raise TypeError("All input arguments must be numbers.")

    return sum(args) / len(args)

#QUESTION 3
while True:
    try:
        user_input = input("Please enter a number: ")
        number = float(user_input)
        print(f"You entered the number: {number}")
        break
    except ValueError:
        print("Invalid input. Please enter a valid number.")

#QUESTION 4

names = ["Alice", "Bob", "Charlie", "Diana", "Ethan"]

with open("names.txt", "w") as file:
    for name in names:
        file.write(name + "\n")

with open("names.txt", "r") as file:
    for line in file:
        print(line.strip())

    #QUESTION 5

celsius_temps = [0, 10, 20, 30, 40]

fahrenheit_temps = list(map(lambda c: c * 9 / 5 + 32, celsius_temps))

print(f"Temperatures in Fahrenheit: {fahrenheit_temps}")

#QUESTION 6
def divide_numbers(numerator, denominator):
    try:
        result = numerator / denominator
        return result
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    except TypeError:
        print("Error: Both numerator and denominator must be numbers.")

        #QUESTION 7
        class NegativeNumberError(Exception):
            pass

        def check_positive(number):
            if number < 0:
                raise NegativeNumberError(f"The number {number} is negative.")

        try:
            check_positive(5)
            check_positive(-3)
        except NegativeNumberError as e:
            print(f"Caught an exception: {e}")

            #QUESTION 8
            import random

            def generate_random_list(size, start, end):
                return [random.randint(start, end) for _ in range(size)]

            def calculate_average(numbers):
                return sum(numbers) / len(numbers) if numbers else 0

            random_numbers = generate_random_list(10, 1, 100)

            average = calculate_average(random_numbers)

            print("Generated numbers:", random_numbers)
            print("Average of the numbers:", average)

            #QUESTION 9(i)
            def extract_emails(text):

                email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

                (email_pattern, text)
                return\
                    "Extracted email addresses:"

            #(ii)
            import re

            def validate_date(date_string):

                date_pattern = r'^\d{4}-\d{2}-\d{2}$'
                if re.match(date_pattern, date_string):
                    return True
                else:
                    return False

            test_dates = ["2023-09-15", "2023-2-5", "2023-12-01", "2023-13-01", "2023-00-10", "2023-09-31"]

            for date in test_dates:
                if validate_date(date):
                    print(f"{date} is a valid date format.")
                else:
                    print(f"{date} is NOT a valid date format.")

                    #(iii)
                    import re

                    def replace_word(text, old_word, new_word):

                        pattern = r'\b' + re.escape(old_word) + r'\b'

                        replaced_text = re.sub(pattern, new_word, text)
                        return replaced_text

                    original_text = "The quick brown fox jumps over the lazy dog. The fox is clever."
                    old_word = "fox"
                    new_word = "cat"

                    result = replace_word(original_text, old_word, new_word)
                    print("Original text:", original_text)
                    print("Modified text:", result)

                    # (iv)
                    import re

                    def split_by_non_alphanumeric(text):
                        parts = re.split(r'[^a-zA-Z0-9]+', text)

                        return [part for part in parts if part]


                    sample_text = "Hello, world! This is a test: 1234; and some symbols: @#&*()"

                    #10
                    import socket

                    def start_server(host='127.0.0.1', port=65432):
                        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
                            try:
                                server_socket.bind((host, port))
                                server_socket.listen()
                                print(f"Server listening on {host}:{port}")

                                while True:
                                    conn, addr = server_socket.accept()
                                    with conn:
                                        print(f"Connected by {addr}")
                                        message = "Hello from server!"
                                        conn.sendall(message.encode('utf-8'))
                            except socket.error as e:
                                print(f"Socket error: {e}")

                    if __name__ == "__main__":
                        start_server()

                        import socket

                        def start_client(host='127.0.0.1', port=65432):
                            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
                                try:
                                    client_socket.connect((host, port))
                                    data = client_socket.recv(1024)
                                    print("Received from server:", data.decode('utf-8'))
                                except ConnectionRefusedError:
                                    print("Connection failed: Is the server running?")
                                except socket.error as e:
                                    print(f"Socket error: {e}")

                        if __name__ == "__main__":
                            start_client()

                            #11
                            import requests
                            import jsond

                            def get_data_from_api(url):
                                """
                                Fetches data from an API using a GET request.

                                Args:
                                    url: The URL of the API endpoint.

                                Returns:
                                    The JSON response from the API, or None if there's an error.  Raises exceptions for HTTP errors.
                                """
                                try:
                                    response = requests.get(url)
                                    response.raise_for_status()  # Raise an exception for bad status codes (e.g., 404, 500)
                                    return response.json()
                                except requests.exceptions.RequestException as e:
                                    print(f"Error fetching data: {e}")
                                    return None
                                except jsond.JSONDeERROR as e:
                                    print(f"Error decoding JSON response: {e}")
                                    return None
                                except Exception as e:
                                    print(f"An unexpected error occurred: {e}")
                                    return None

                            # Example usage (replace with your API endpoint):
                            api_url = "https://api.example.com/data"  # Replace with your API endpoint
                            data = get_data_from_api(api_url)

                            if data:
                                print(data)
