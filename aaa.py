
def fun(start,end):
    print(start)
    if start==end:
        return end
    return fun(start+1,end)
    
fun(end=1000,start=1)

