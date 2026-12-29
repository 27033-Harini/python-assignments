def reverse_words(input_string: str) -> str:
    """
    This function takes a string as input and returns a new string with the words in reverse order.
    
    Parameters:
    input_string (str): The string to be reversed.
    
    Returns:
    str: A new string with the words in reverse order.
    """
    # Split the input string into words
    words = input_string.split()
    
    # Reverse each word in the list of words
    reversed_words = []
    for word in words:
        reversed_words.append(word[::-1])
    
    # Join the reversed list of words back into a single string
    reversed_string = ' '.join(reversed_words)
    
    return reversed_string

def main():
    # Example usage of the reverse_words function
    try:
        input_string = input("Enter a string to reverse the words: ")
        reversed_string = reverse_words(input_string)
        print("Original string:", input_string)
        print("Reversed string:", reversed_string)
    except EOFError:
        print("\nNo input provided. Exiting the program.")
    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")
    except Exception as e:
        print("An error occurred:", e)

if __name__ == "__main__":
    main()