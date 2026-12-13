 # def remove_spaces(text):
    # Removes all whitespace characters and joins the remaining parts
    # return "".join(text.split())

# 1. Prompt the user to enter text from the terminal
# user_input = input("Enter text with spaces: ")

# 2. Pass the input into your function
# result = remove_spaces(user_input)

# 3. Print the final output
# print("Result without spaces:", result)



# Alternative (simple space replacement):
# return text.replace(" ", "")
# "8 j 8   mBliB8g  imjB8B8  jl  B" -> "8j8mBliB8gimjB8B8jlB"
# "8 8 Bi fk8h B 8 BB8B B B  B888 c hl8 BhB fd" -> "88Bifk8hB8BB8BBBB888chl8BhBfd"
# "8aaaaa dddd r     " -> "8aaaaaddddr"

def remove_spaces(text):
    return text.replace(' ', '')

assert remove_spaces("8 j 8   mBliB8g  imjB8B8  jl  B") == "8j8mBliB8gimjB8B8jlB"
assert remove_spaces("8 8 Bi fk8h B 8 BB8B B B  B888 c hl8 BhB fd") == "88Bifk8hB8BB8BBBB888chl8BhBfd"
assert remove_spaces("8aaaaa dddd r     ") == "8aaaaaddddr" 

#user_input = input('Enter your text? ')
#result = remove_spaces(user_input)
#print('Result without spaces:', result)
