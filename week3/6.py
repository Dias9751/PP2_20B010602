import json

f = open('input.txt', 'r')
text = f.read()
teacher = json.loads(text)

print(teacher['name'], teacher['surname'])

"""
#reading
file = open("Pubkey.txt","r") 
file.read()
file.close()
 
#writing
file = open("Results.txt","w")
file.write(data)
file.close()
"""