# inp=”recursion is easy” 
# output= [“rEcUrSiOn”,’iS’,”eAsY”]

str = 'recursion is easy'
def rec(start,str, ans,
    new):
   
    n = len(str)-1
    if start >= n:
        return ans
    
    new +=str[start]
        
    if str[start] == ' ':
        ans+=new
        print(ans)
        
    rec(start+1,str ,'','')
    
    
    
print(rec(0,str,'',''))
    
    
