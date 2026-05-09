lisste=[1,22,32,4,59,6,7,18,98]
fl=list(filter(lambda x:x >10,lisste))
print(fl)

def my_function(x):
    return x>10
some_des_list=[1,2,88,47,9,30,98,0,20]
filtred_list=list(filter(my_function,some_des_list))
print(filtred_list)

sum_lambda=lambda x,y:x+y
print(sum_lambda(5,10))