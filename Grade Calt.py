def calculate_grade(*score):
  
  Average=sum(score)/len(score)
  print(Average)
  
  if (Average>=90):
    print("You Got Grade A!")
    print("Excellent"*3)
  
    
  elif(Average>=75):
    print("You got Grade B!")
    print("Good"*2)
    
  elif(Average>=60):
    print("You got Grade C")
    print("Average"*2)
    
  else:
    print("Need improvemenrt. Keep it up!!")
  

    
calculate_grade(85,90,78)   
calculate_grade(95,100,89)
calculate_grade(60,30,30)