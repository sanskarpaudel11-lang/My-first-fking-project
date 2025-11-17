#Dictionary
grades={'ram':'A+','Shyam':'B+', 'Hari':'A'}
result=list(grades.values())
step2=result.count('A+')
print(step2)

#string
user_input='i love python'
result=user_input.count('python')
print(result)

#replace method
user_input='I love south indian movies'.title()
step1=user_input.split()
print(' '.join(step1[::-1]))

#ksn
email='laxman.kc123@gmail.com'
step1=email.split('@')[0]
step2=step1.replace('.','')
print(step2) 