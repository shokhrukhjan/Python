#1task
# a=input("Ismingizni kiriting: ")
# b=input("Tug'ilgan yilingizni kiriting: ")
# y=2025-int(b)
# print(y)
#2task
# txt = 'LMaasleitbtui'
# print(txt[::2])
# 3task
# txt = 'MsaatmiazD'
# print(txt[::2])
#4task
# txt = "I'am John. I am from London"
# print(txt.split( )[-1])
#5task
# a=input("Teskari o'girish uchun matn kiriting: ")
# print(a[::-1])
#6task
# a=input("Unli harflarni sanash uchun so'z kiriting: ")
# print(a.count("a")+a.count("o")+a.count("i")+a.count("e")+a.count("u")+a.count("o'"))
#7task
# MyList=input("List elementlarini kiriting: ")
# print(max(MyList))
#8task
# txt=input("Palindromlikka tekshirish uchun so'z kiriting: ")
# if txt==txt[::-1]:
#     print("Palindrom")
# else:
#     print("Palindrom emas")
#9task
# email=input("Emailni kiriting: ")
# if '@' in email:
#     domain=email.split('@')[1]
#     print('domain: ', domain)
# else:
#     print("Email noto'g'ri kiritilgan")
#10task
# import random
# import string

# # Ask user how long the password should be
# length = int(input("Enter password length: "))

# # Define possible characters
# letters = string.ascii_letters       # a-z, A-Z
# digits = string.digits               # 0-9
# specials = string.punctuation        # !@#$%^&*()_+ etc.

# # Combine all character sets
# all_chars = letters + digits + specials

# # Randomly choose characters
# password = ''.join(random.choice(all_chars) for _ in range(length))

# print("Generated password:", password)
