import random
import subprocess
import time
l=[]
s=[]


def ram():
  for i in range(100):
    
   a=random.randint(1,90)
   if a in l:
     i=0
   else:
      s=str(a)
      print(a)
      #if len(s)>1:
      # for j in s: 
      #  subprocess.call(["say",str(j)])
      l.append(a)
      subprocess.call(["say",str(a)])
      time.sleep(1)
      if len(l)<90:
    
       ram()

ram()
print(len(l))
