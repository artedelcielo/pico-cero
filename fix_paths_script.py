import re

file_path = 'force_fix_59.py'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace backslashes in paths within the dictionary
new_content = content.replace('\\\\', '/')
# Also replace single backslashes if any (though usually it's double in the file for raw strings)
new_content = new_content.replace('\\', '/')

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(new_content)
print("force_fix_59.py fixed for Linux.")
