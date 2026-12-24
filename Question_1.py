def Char_check(char):
    if(char=="A" or char=="a" or char=="E" or char=="e" or char=="I" or char=="i" or char=="O" or char=="o" or char=="U" or char=="u" ):
        return True
    else:
        return False

def main():

    A = input("enter a character:")
    Ans = Char_check(A)

    if(Ans):
        print("Vowel")
    else:
        print("Consonant")

if __name__ == "__main__":
    main()