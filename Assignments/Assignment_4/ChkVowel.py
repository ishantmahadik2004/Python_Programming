'''Write a program which accepts one number charcter and checks whether it is vowel or consonant

    Input:  a
    Vowel:  Vowel
'''

def CheckVowel(ch):
    if((ch == 'a') or (ch == 'e') or (ch == 'i') or (ch == 'o') or (ch == 'u') or 
       (ch == 'A') or (ch == 'E') or (ch == 'I') or (ch == 'O') or (ch == 'U')):
        return True
    else:
        return False

def main():
    character = input("Enter character: ")
    bRet = CheckVowel(character)

    if(bRet == True):
        print("Vowel")
    else:
        print("Consonant")

if(__name__ == "__main__"):
    main()