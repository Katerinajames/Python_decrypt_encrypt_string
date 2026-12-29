
message = "daed era meht fo owt fi terces a peek nac eerhT"
translated = ""
i = len(message) - 1

print("The length of our message is", len(message))
print("------------------------------")

while i >= 0:
    translated = translated + message[i]
    i = i - 1

print("-------------------------")
print(translated)
