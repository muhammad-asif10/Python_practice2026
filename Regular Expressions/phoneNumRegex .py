import re

phoneNumRegex = re.compile(r'(\d\d\d\d)-(\d\d\d\d\d\d\d)')
mo = phoneNumRegex.search('My number is 0327-6814914.')
print('Phone number found: ' + mo.group())

print("First part of Number:",mo.group(1))
print("Second part of Number:",mo.group(2))
