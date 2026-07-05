def split_bill(total_bill,tip_percent,*names):
  
  tip_amount=(tip_percent/100)*total_bill
  grand_total=total_bill+tip_amount
  print(grand_total)
  
  
  money_dstrb=grand_total/len(names)
  
  for x in names:
    print(x,"owes" , money_dstrb)
  
 
  
split_bill(1000,10,"Khushi","Liora","Juno")


def Generate_recepit(customer_name,*items):
 print("-----------Recepit------------")
 print(f"Customer {customer_name}")
 
 total=0
  
 for both in items:
    a,b=both
    total=total+b
    
    print(f"{a}    {b}")
    
   
    
    
    
 print(f"Total  {total}")   
    
    

    
    
Generate_recepit("Khushi",("Chips",15),("Mango",70),("Colddrink",40))