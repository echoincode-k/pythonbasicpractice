def vending_machine(Budget,item_price,_item_name):
  
  
  
  if (Budget>=item_price):
    changed_return=Budget-item_price
    a=f"Dispensing  {_item_name}.Changed returend: {changed_return} to you."
    print(a)
    
    
  elif (Budget<item_price) :
    Needed=item_price-Budget
    print(f"Insufficient Funds.U need {Needed} more.")
    
  # else:
  #   print("Machine is not working")

    
vending_machine(50,30,"Chips")