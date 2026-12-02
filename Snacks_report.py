try:
    with open("snacks.txt", 'r') as file:
        line = file.readline()
        rows = []
        sold = {}
        kinds = {}
        while line != '':
             row = line.strip()
             if row == '':
                 line = file.readline()
                 continue
             else:
                 fields = row.split(',')
                 name , snack , amount = fields[0] , fields[1] , fields[2]
                 try:
                     amount = int(amount)
                 except ValueError:
                     line = file.readline()
                     continue
                 else:
                     rows.append((name, snack, amount))
                     sold[name] = amount
                     if snack in kinds:
                          kinds[snack].append(name)
                     else:
                          kinds[snack] = [name]    
             line = file.readline()
        
        print(len(rows))
        print('Sold:', sold)
        print('Kinds:', kinds)
        print(len(kinds['chips']))
        file.close()

except FileNotFoundError:
       print('File not found')
else:
    try:
       with open('big.txt', 'w') as file2:
            for name, snack, amount in rows:
                if amount >= 3:
                   file2.write(name + "\n")
               
            file2.close()
                   
    except FileNotFoundError:
           print('File not found')
               