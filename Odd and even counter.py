n=5
results=[]
odd_count=0
even_count=0
for number in range(1,n+1):
    if number % 2 == 0:
        pending_res={'number':number,'type':'Even'}
        results.append(pending_res)
    else:
        pending_res={'number':number,'type':'Odd'}
        results.append(pending_res)
print(results)

odd_count=len([x for x in results if x['type']=='Odd'])
even_count=len([x for x in results if x['type']=='Even'])

print(odd_count,even_count)

new_list=range(1,21)

divisible_by3=len([x for x in new_list if x % 3 == 0])
print(divisible_by3)


other_list=range(1,51)
divisible_2_3=[x for x in other_list if (x % 3 == 0) and (x % 2 != 0)]
len(divisible_2_3)

print(divisible_2_3,len(divisible_2_3))
