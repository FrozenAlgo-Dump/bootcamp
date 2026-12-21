def decode(message):
    # first step swap the case  
    message=message.swapcase()
    # print(message)
    
    # digit sawping
    digitSwappedMessage = ""
    for ch in message:
        if ch.isdigit():
            digitSwappedMessage += str(9 - int(ch))
        else:
            digitSwappedMessage += ch
            
    # print(digitSwappedMessage)
    
    # words reversing  
    words = digitSwappedMessage.split()
    decodedWords = []
    
    for word in words:
        decodedWords.append(word[::-1])
    
    decodedMessage = " ".join(decodedWords)
    
    print(decodedMessage)
    
    # vowel check 
    allVowels = "aeiouAEIOU"
    vowelCount = 0 
    
    for ch in decodedMessage:
        if ch in allVowels:
            vowelCount += 1
            
    print("Vowels : " , vowelCount)

    # longestWord and palindromeCount 
    longestWord = decodedWords[0]
    palindromeCount = 0
    
    for word in decodedWords:
        if len(word)> len(longestWord):
            longestWord = word
    
    print("Longest Word : ",longestWord)
        
    for word in decodedWords:      
        if len(word)>=3:
            if word.lower() == word[::-1].lower():
                palindromeCount +=1
                
    if palindromeCount >= 2 :
        print("Palindrome - Rich ")
    else:
        print("Ordinary ")
        
        
        
encodedmessage  = input()

# some validations before the function call 
if len(encodedmessage)>=1 and len(encodedmessage)<=200:
    
    if encodedmessage != encodedmessage.strip():
        print("Leading or trailing spaces found !")
    elif "  " in encodedmessage:
        print("Avoid entering double spaces in the message !")
    else:
        decode(encodedmessage)
        
else:
    print("Message must be between 1-200 charecters")

