
def minimumBribes(q):
    bribes = 0
    n = len(q)
    
    for i in range(n-1, -1, -1):  # start from the end of the queue
        if q[i] - (i + 1) > 2:
            print("Too chaotic")
            return
        
        # Count how many times this person was overtaken
        # They could only have been bribed by people from max(0, q[i]-2) to i-1
        for j in range(max(0, q[i]-2), i):
            if q[j] > q[i]:
                bribes += 1
    
    print(bribes)

test=[[1,2,3,4,5,6],[1,2,3,4,5,6],[1,2,3,4,5,6],[1,2,3,4,5,6],[1,2,3,4,5,6],[1,2,3,4,5,6]]
test2=[1,5,2,4,3,6]

row=len(test)
columns=len(test[0])


def twoStrings(s1, s2):
     
    for i in s1:
        if i in s2:
            return 'YES'
    return 'NO'

mario='fcrxzwscanmligyxyvym'
fresh='jxwtrhvujlmrpdoqbisbwhmgpmeoke'
twoStrings(mario,fresh)
count=0


for i in (mario):
    if i in fresh:
        mario=mario.replace(i,"",1)
        fresh=fresh.replace(i,"",1)
to_remove=len(mario)+len(fresh)

x='AAAA'
y='BBBBB'
z='ABABABAB'
h='BABABA'
m='aabbc'

def alternatingCharacters(s):
    count=0
    for i in range(len(s)-1):
        if s[i]==s[i+1]:
            count+=1    
    return count


def isValid(s):
    unique_letter=[]
    values={}
    counts=[]
    for i in s:
        letter_count=s.count(i)
        letter=i
        if letter not in unique_letter:
            unique_letter.append(letter)
            counts.append(letter_count)
            values.append({'letter':i,'count':letter_count})   
    most_common=max(counts,key=counts.count)
    
    if len(set(counts))==1:
        return "YES"
    elif len(set(counts))==2 and list(set(counts))[0]==most_common and list(set(counts))[1]==list(set(counts))[0]+1:
        return "YES"
    return 'NO'
isValid(m)

s='aabbc'
def isValid(s):
# Count frequency of each character
freq = {}
for ch in s:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

# Count how many characters have each frequency
counts = {}
for f in freq.values():
    if f in counts:
        counts[f] += 1
    else:
        counts[f] = 1

    if len(counts) == 1:
        print('yes')

    if len(counts) == 2:
        keys = list(counts.keys())
        k1, k2 = keys[0], keys[1]
        v1, v2 = counts[k1], counts[k2]

        # Check if one frequency occurs only once
        if (v1 == 1 and (k1 - k2 == 1 or k1 == 1)) or (v2 == 1 and (k2 - k1 == 1 or k2 == 1)):
            return "YES"

    return "NO"