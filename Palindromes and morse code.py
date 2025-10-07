def getMaxSubstrings(s,k):
    palindromes = []
    n = len(s) 
    for i in range(n):
        for j in range(i+k,n+1):
            substring=s[i:j]
            if substring == substring[::-1]:
                palindromes.append((i,j))
    palindromes.sort(key=lambda x: x[1])
    count=0
    last_end=-1
    for start,end in palindromes:
        if start >= last_end:
            count+=1
            last_end=end

    return count

def count_max_non_overlapping_palindromes(s, k):
    n = len(s)
    palindromes = []

    # Step 1: find all palindromic substrings with length >= k
    for i in range(n):
        for j in range(i + k, n + 1):
            substring = s[i:j]
            if substring == substring[::-1]:
                palindromes.append((i, j))  # interval [i, j)

    # Step 2: sort by end index (classic interval scheduling strategy)
    palindromes.sort(key=lambda x: x[1])

    # Step 3: greedy DP to pick max non-overlapping intervals
    count = 0
    last_end = -1
    for start, end in palindromes:
        if start >= last_end:  # non-overlapping
            count += 1
            last_end = end

    return count

count_max_non_overlapping_palindromes("ababababababababa",3)
k=3
word="ababababababababa"
palindromes = []
n = len(word) 
for i in range(n):
    for j in range(i+k,n+1):
        substring=word[i:j]
        if substring == substring[::-1]:
            palindromes.append((i,j))
palindromes.sort(key=lambda x: x[1])
count=0
last_end=-1
for start,end in palindromes:
    if start >= last_end:
        count+=1
        last_end=end


morse='  .... . -.--   .--- ..- -.. .         '
my_dict={"H": "....", "E": ".", "Y": "-.--", "J":'.---','U':'..-','D':'-..'}

morse=morse.strip()
words_morse=morse.split('   ')
decoded_words=[]
for w in words_morse:
    letters=w.split(" ")
    actual_word=[]
    for b in letters:
        if b:
            key=[k for k,v in my_dict.items() if v==b][0]
            actual_word.append(key)
    decoded_words.append(''.join(actual_word))
result=' '.join(decoded_words)


array1=[1,5,4,6,3,4,4,4]
array3=[1*1,5*5,6*6,3*3,4*4,16,4*4,4*4]
array2=[x**2 for x in array1]
sum(array1)

def comp(array1, array2):
    if array1=="" or array2=="":
        return False
    elif array1 and array2 and len(array1)==len(array2):
        if sum(array1)>sum(array2):
            smaller_array=array2
            larger_array=array1
        else:
            smaller_array=array1
            larger_array=array2
    elif array1 and array2 and array1==array2:
        return True
    else:
        return True
    for i in smaller_array:
        if i**2 in larger_array:
            larger_array.remove(i**2)
        else: 
            return False
    if len(larger_array)==0:
        return True
    else:
        return False
    

        


a1 = [121, 144, 19, 161, 19, 144, 19, 11]
a2 = [11*11, 121*121, 144*144, 19*19, 161*161, 19*19, 144*144, 19*19]

comp(array1,array3)

my_string="aaaaabbbbbbb"

recipe={'flour': 500, 'sugar': 200, 'eggs': 1} 
available={'flour': 1200, 'sugar': 1200, 'eggs': 5, 'milk': 200}
number_of_bakes=[]
for i in recipe.keys():
    for j in available.keys():
        if i==j:
            number_of_bakes.append(int(available[j]/recipe[i]))
print(min(number_of_bakes))

    
seconds_measure=1
minutes=60*seconds_measure
hours=60*minutes
days=hours*24
years=days*365

seconds=5552236
seconds_counter=seconds
measure_list=[years,days,hours,minutes,seconds_measure]
name_list=['year','day','hour','minute','second']
time_list=[]



for i in measure_list:
    time_list.append(int(seconds_counter/i))
    seconds_counter=seconds_counter-(int(seconds_counter/i)*i)

for i in range(len(name_list)):
    if time_list[i]>1:
        name_list[i]=name_list[i]+'s'

final_dic=dict(zip(name_list,time_list))
final_message=[]

for i in final_dic:
    if final_dic[i]>0:
        final_message.append(str(final_dic[i])+' '+i)





# for i in range(len(n)-1,-1,-1):
#     for j in range(i-1,-1,-1):
#         if n[i]>n[j]:
#             new_first_number=n.pop(i)
#             number_to_change=sorted(n[j:])
#             same_number=n[0:j]
#             same_number.append(new_first_number)
#             break
# final_result=same_number+number_to_change




# while len(checking_num)!=len(n):
#     for i in range(len(checking_num)-1,-1,-1):
#         for j in range(len(n)-1,-1,-1):
#             if n[i]>checking_num[j]:
#                 first_number=checking_num.pop(j)
#             break
n=['4','1','4']
checking_num=[]           
if not checking_num :
    checking_num.append(n[-1])
success=False

while not success:
    for i in range(len(checking_num)-1,-1,-1):
        if checking_num[i]>n[(len(n)-len(checking_num)-1)]:
            success=True
            index_number=i
            break
    checking_num.insert(0,n[(len(n)-len(checking_num))-1])

to_add=checking_num.pop(index_number+1)

checking_num=sorted(checking_num)
checking_num.insert(0,to_add)
if len(checking_num)==len(n):   
    results= n[0:len(n)-len(checking_num)] if len(n) >2  else [] +[to_add]+checking_num
