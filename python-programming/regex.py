import re
text ="contact me a 8513097807"
str = re.findall(r"\d",text)
print(str)

update_text = re.sub(r"\d+","X",text)
print(update_text)