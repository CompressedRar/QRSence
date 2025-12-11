

def caesarCypher(word, shift):

    
    print(word, end=" - ")
    for i in word:
        if i == " ":
            print(i, end="")
        else:
            if ord(i) + shift > 90:
                num = 64 + (ord(i) + shift - 90)
                converted = chr(num)
            else:

                converted = chr(ord(i) + shift)
            print(converted, end="")
        

def keywordCipher(word, keyword):
    noDups = []
    alpha = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
    base = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
    for i in word.lower():
        if i not in noDups:
            noDups.append(i)
            alpha.remove(i)
    
    joined = noDups + alpha
    print(keyword, end=" - ")
    for i in keyword.lower():
        if i == " ":
            print(" ", end="")
        else:
            print(joined[base.index(i)].upper(),end="")


def giovanni(word, keyletter, theword):
    #nth letter - 26 = length
    noDups = []
    alpha = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
    base = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']

    for i in word.lower():
        if i not in noDups:
            noDups.append(i)
            alpha.remove(i)
    
    joined = noDups + alpha #joined list

    newlist =  joined[26 - base.index(keyletter):] + joined[:26 - base.index(keyletter)]
    print(theword, end=" - ")
    for i in theword.lower():
        if i == " ":
            print(" ", end="")
        else:
            print(newlist[base.index(i)].upper(),end="")

def transposition(word):
    words = word.split()
    converted = ""
    
    for i in words:
        for e in i:
            converted+=e
    cipher = ""
    for i in range(0, len(converted), 2):
        cipher+=converted[i]
    for i in range(1, len(converted), 2):
        cipher+=converted[i]
         
    print(word,"-" ,cipher)

def main():
    #[a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y,z]
    #[x,y,z,a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w]
    words = ["ASSURANCE", "CYBERSECURITY", "INFINITY","SAMPLING", "MORNING", "EXAMINATION", "MASTER", "SYSTEM", "VISUAL STUDIO","BACHELOR OF SCIENCE IN COMPUTER SCIENCE"]

    print("Caesar Cipher: ")
    for i in words:
        caesarCypher(i, 3)
        print()
    print()
    print("\nKeyword Cipher: ")
    for i in words:
        keywordCipher("METHODS", i)
        print()
    print()
    print("Giovanni Method")
    for i in words:
        giovanni("methods", 'c',i)
        print()
    print()
    print("Transposition Technique")
    for i in words:
        transposition(i)

main()