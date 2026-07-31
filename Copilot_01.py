# Given a string "Python Programming", convert the entire string to uppercase and lowercase separately.
str1="Pyhton Programming "
print(str1.lower())
print(str1.upper())

str2= "Data Science"
new= str2.replace("Science","Analytics")
print(new)

str3="Artificial Intelligence"
r=str3.split()
print(r)

str4="Hello World"
print(str4.startswith("Hello"), str4.endswith("World"))

str5="Machine Learning"
print(str5.find("Learning"))

str6="OpenAI GPT"
print(str6.count("P"))

str7=" Python "
print(str7.strip())


str8="Copilot is amazing"
print(str8.find("amazing"), str8.endswith("amazing"))


str9="developer"
print(str9.title())

str10="Python,Java,C++"
print(str10.replace(",", " "))

# wrd1="Python"
# wrd2="java"
# wrd3="c++"
# print(" ".join([wrd1,wrd2,wrd3]))


str11="Knowledge is Power"
print(str11.replace(" ","-"))

str12="123456"
print(str12.isalnum())
print(str12.isnumeric())

str13="Hello"
print(str13.islower())
print(str13.isupper())
print(str13.istitle())

str14="Pyhton Programming"
# print(str14.__len__())
print(len(str14))

str15="String Manipulation"
print(str15.count("i"))


## ***************** String Slicing ************

wrd="Pyhton Programming" 
print(wrd[7:].upper())

wrd1="Data Science" 
print(wrd1.replace("Data","Big"))
print(wrd1[:4].replace(wrd1[:4],"Big"))

wrd2="Artificial intelligence"
print(wrd2[11:].count("i"))

wrd3="Hello World"
print(wrd3[6:].startswith("w"))
print(wrd3[6:].endswith("d"))

wrd4="Machine learning"
print(wrd4[6::-1])

wrd5="OpenAI GPT"
print(wrd5[7:].isupper())

wrd6=" Python Programming "
print(wrd6[7:].strip())

wrd7="Copilot is amazing"
sliced = wrd7[11:]
new_word=wrd7.replace(sliced, "powerful")
print(sliced)
print(new_word)

wrd8="developer"
print(wrd8[0:7].capitalize())

# wrd9="Python,java,c++"
# text=wrd9.split()
# print(text[1])


text = "Python,Java,C++"
# Slice "Java"
java_part = text[7:11]   # indexes 7 to 11
print("Sliced word:", java_part)

# Split the whole string by commas
split_parts = text.split(",")
print("Split result:", split_parts)

# Join with " | "
joined_result = " | ".join(split_parts)
print("Joined result:", joined_result)

 
wrd10="Knowledge is power"
knwg=wrd10[0:10]
print(knwg)
print(wrd10[0:10])
print(wrd10.replace(" ","_"))

wrd11="12345"
slc=wrd11[2:]
print(slc)
print(slc.isnumeric())

wrd12="HELLO"
slc1=wrd12[0:4]
print(slc1)
print(slc1.isupper())

wrd13="Python Programming"
slic=wrd13[0:6]
print(slic)
print(len(wrd13))
