hola="abcs123Df"
my_list=list(hola)

if len(my_list) % 2 != 0:
    my_list.append('_')

second_list=[]
for i in range(0,len(my_list),2):
    second_list.append(''.join(my_list[i:i+2]))
print(second_list)


def solution(text, ending):
    if ending == text[len(text)-len(ending):len(text)]:
        return 'true'
    else:
        return 'false'
    

chao='abcdeaB'

def duplicate_count(text):
    text.lower()
    dic={}
    for i in text:
        if i not in dic:
            dic[i]=1
        else:
            dic[i]+=1
            
    count=sum(1 for v in dic.values() if v>=2)
    return count

duplicate_count(chao)
def zero(x=''):
    return int(eval(f'0{x}'))
def one(x=''):
    return int(eval(f'1{x}'))
def two(x=''):
    return int(eval(f'2{x}'))
def plus(x=''):
    return f'+{x}'
def times(x=''):
    return f'*{x}'
def minus(x=''):
    return f'-{x}'
def divided_by(x=''):
    return f'/{x}'

