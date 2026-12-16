import re

def text_cleaner(text):
    # removing special chars
    text =re.sub(r"[^\w\s]","",text)
    
    # removing extra spaces
    update_text = text.strip()
    
    return update_text.lower()

str = input("Enter the text to perform clean up operation:")
result = text_cleaner(str)
print(result)
     