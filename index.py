my_list = ["mommy", "hannah", "murder for a jar of red rum", "mom", "seagull", "tomato", "no", "lemon", "no melon", "some men", "interpret nine memos", "madam"]
for items in my_list: 
    clean_items = items.lower().replace(" ", "").replace(",", "")
    
    
    if clean_items == clean_items[::-1]:
      print(f"{items} is a palindrome")
    else:
       print(f"{items} is not a palindrome")
       
    