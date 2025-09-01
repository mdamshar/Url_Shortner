import random
import string

#2nd
CHARACTER_SET = string.ascii_letters + string.digits

#3rd
def generate_short_code(length=6):
    generated_code = "".join(random.choices(CHARACTER_SET,k=length))
    return generated_code

#4th
if __name__ == '__main__' :
    print("Testing generated short code")
    print("generating 5 codes with default length (6) : ")
    for _ in range(5):
        print(generate_short_code())
    print("\\n" + "-"*20 + "\\n")
    print("generating shortcode with custom length = 8:")
    print(generate_short_code(length=8))
    print("\\n" + "---Test completed ---")