num=int(input())
add=0
while True:
  num=num+1
  add=add+1
  for i in range(2, num//2+1):
    if num%i==0:
      print("non prime number")
    
      break
  else:
    print("prime number")
    print("add", add)
    break        
    
            

       

