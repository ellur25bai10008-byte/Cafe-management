import pandas as pd
Menu={'Item ID':['Name','Category','Price','Description']}
Orders={'Order ID':['Name','Order','Date','Time','Bill']}
Sales={'Date':['Sales','Orders']}
    
def Add():
    no=int(input(f"How many menu items do you want to add"))
    while no>0:
        try:
            iid=int(input("Enter Item id"))
            if iid not in Menu:
                mname=input("Enter item name")
                mcat=input("Enter category")
                mpri=float(input("Enter price"))
                mdes=input("Enter the description")
                details=[mname,mcat,mpri,mdes]
                Menu.setdefault(iid,details)
                print("Menu added sucessfully")
            else:
                print("Item ID already exist")
        except ValueError:
            print("Invalid input")
        no-=1

def Place():
    Displayall(Menu)
    Order=[]
    Bill=0
    Count=0
    try:
        oid=int(input("Enter order ID: "))
        if oid in Orders:
            print("Order ID already exists.")
            return
        while True:
            if oid not in Orders:
                tempid=int(input("Enter ID"))
                if tempid in Menu:
                    Order.append(Menu[tempid][0])
                    Bill+=Menu[tempid][2]
                    print(f"Added {Menu[tempid][0]}.Current Bill:{Bill}")
                else:
                    print("Item not present")
                Count+=1
                choice=input("Do you want to order more:-\n'Y' for yes\n'N' for no")
                if choice.lower()=='n':
                    Custname=input("Enter Customer's name")
                    Date=input("Enter date (dd/mm/yyyy)")
                    Time=input("Enter time (hours:minutes)")
                    details=[Custname,Order,Date,Time,Bill]
                    Orders.setdefault(oid,details)
                    if Date not in Sales:
                        Values=[Bill,Count]
                        Sales.setdefault(Date,Values)
                    else:
                        Sales[Date][0]+=Bill
                        Sales[Date][1]+=Count
                    print("Order placed successfully!")
                    break
            else:
                print("Order ID already exists")
    except ValueError:
            print("Invalid input")

def FormatLists(df):
    tempdf=df.copy()    
    for col in tempdf.columns:
        tempdf[col]=tempdf[col].apply(lambda x: ", ".join(map(str, x)) if isinstance(x, list) else x)
    return tempdf
            
def Displayall(field):
    df_vertical=pd.DataFrame(field)
    df_horizontal=df_vertical.T
    df_horizontal.columns=df_horizontal.iloc[0]
    df_final=df_horizontal[1:]
    if df_final.empty:
        print("No records to display.")
    else:
        df_clean=FormatLists(df_final)
        print(df_clean.to_markdown(tablefmt="grid",stralign="center"))

def Search(tempfield,field,index=None,search=None):
    found=False
    if search==None:
        for i in field:
            if i==index:
                tempfield.setdefault(i,field[i])
                found=True
    else:
        for i in field:
            if str(field[i][index]).lower()==search.lower():
                tempfield.setdefault(i,field[i])
                found=True
    if found:
        Displayall(tempfield)
    else:
        print("No records found")
            
def Select(field):
    while True:
        if field=='Menu':
            tempfield={'Item ID':['Name','Category','Price','Description']}
            try:
                ch0=int(input("What do you want:-\n1)Select an item by a category\n2)Select a specific item\n3)Quit"))
                if ch0==1:
                    ch1=int(input("Enter your choice:-\n1)Search by name\n2)Search by category\n3)Search by price"))
                    if ch1==1:
                        name=input("Enter item name")
                        Search(tempfield,Menu,0,name)
                    elif ch1==2:
                        cat=input("Enter category")
                        Search(tempfield,Menu,1,cat)
                    elif ch1==3:
                        pri=input("Enter price")
                        Search(tempfield,Menu,2,pri)
                    else:
                        print("Invalid Choice")
                elif ch0==2:
                    tempid=int(input("Enter Item ID"))
                    Search(tempfield,Menu,tempid)
                elif ch0==3:
                    print("Quitting...")
                    break
                else:
                    print("Invalid Choice\nTry again")
            except ValueError:
                print("Invalid input\nTry Again...")
        elif field=='Orders':
            tempfield={'Order ID':['Name','Order','Date','Time','Bill']}
            try:
                ch0=int(input("What do you want:-\n1)Select Orders by a category\n2)Select a specific order\n3)Quit"))
                if ch0==1:
                    ch1=int(input("Enter your choice:-\n1)Search by name\n2)Search by date"))
                    if ch1==1:
                        oname=input("Enter name")
                        Search(tempfield,Orders,0,oname)
                    elif ch1==2:
                        odate=input("Enter date (dd/mm/yyyy)")
                        Search(tempfield,Orders,2,odate)
                    else:
                        print("Invalid Choice")
                elif ch0==2:
                    tempid=int(input("Enter order id"))
                    Search(tempfield,Orders,tempid)
                elif ch0==3:
                    print("Quitting...")
                    break
                else:
                    print("Invalid Choice\nTry again")
            except ValueError:
                print("Invalid input\nTry Again...")
        else:
            tempfield={'Date':['Sales','Orders']}
            try:
                ch0=int(input("What do you want:-\n1)Display all sales\n2)Search by date\n3)Quit"))
                if ch0==1:
                    Displayall(Sales)
                elif ch0==2:
                    tempdat=input("Enter date (dd/mm/yyyy)")
                    Search(tempfield,Sales,tempdat)
                elif ch0==3:
                    print("Quitting...")
                    break
                else:
                    print("Invalid Choice\nTry again")
            except ValueError:
                print("Invalid input\nTry Again...")

def check(field,te_id):
    if te_id in field:
        return True
    else:
        print("No records found")
        return False
        
def Update(field,te_id,index,value):
    field[te_id][index]=value
    print("Updated successfully")


def Modify(field):
    while True:
        if field=='Menu':
            try:
                ch2=int(input("What do you want to do\n1)Update name\n2)Update category\n3)Update price\n4)Update description\n5)Quit"))
                if ch2==1:
                    tempid=int(input("Enter Item ID"))
                    if check(Menu,tempid):
                        newname=input("Update name")
                        Update(Menu,tempid,0,newname)
                elif ch2==2:
                    tempid=int(input("Enter Item ID"))
                    if check(Menu,tempid):
                        newcat=input("Update category")
                        Update(Menu,tempid,1,newcat)
                elif ch2==3:
                    tempid=int(input("Enter Item ID"))
                    if check(Menu,tempid):
                        newpri=float(input("Update price"))
                        Update(Menu,tempid,2,newpri)
                elif ch2==4:
                    tempid=int(input("Enter Item ID"))
                    if check(Menu,tempid):
                        newdes=input("Update description")
                        Update(Menu,tempid,3,newdes)
                elif ch2==5:
                    print("Exiting...")
                    break
                else:
                    print("Invalid Choice\nTry Again...")
            except ValueError:
                print("Invalid Input")
        else:
            try:
                ch2=int(input("What do you want to do\n1)Update name\n2)Update order\n3)Update date\n4)Update time\n5)Update bill\n6)Quit"))
                if ch2==1:
                    tempid=int(input("Enter order id"))
                    if check(Orders,tempid):
                        newname=input("Update name")
                        Update(Orders,tempid,0,newname)
                elif ch2==2:
                    tempid=int(input("Enter order id"))
                    if check(Orders,tempid):
                        neword=eval(input("Update order [Order1,Order2,...]"))
                        Update(Orders,tempid,1,neword)
                elif ch2==3:
                    tempid=int(input("Enter order id"))
                    if check(Orders,tempid):
                        newdat=input("Update date (dd/mm/yyyy)")
                        Update(Orders,tempid,2,newdat)
                elif ch2==4:
                    tempid=int(input("Enter order id"))
                    if check(Orders,tempid):
                        newtim=input("Update time (hours:minutes)")
                        Update(Orders,tempid,3,newtim)
                elif ch2==5:
                    tempid=int(input("Enter order id"))
                    if check(Orders,tempid):
                        newbill=float(input("Update Bill"))
                        Update(Orders,tempid,4,newbill)
                elif ch2==6:
                    print("Exiting...")
                    break
                else:
                    print("Invalid Choice\nTry Again...")
            except ValueError:
                print("Invalid Input")


def Delete(field):
    if field=='Menu':
        try:
            tempid=int(input("Enter Item ID"))
            if tempid in Menu:
                remove=Menu.pop(tempid)
                print(tempid,':',remove,"has been removed")
            else:
                print("Records doesn't exist")
        except ValueError:
            print("Invalid input")
    else:
        try:
            tempid=int(input("Enter order id"))
            if tempid in Orders:
                remove=Orders.pop(tempid)
                print(tempid,':',remove,"has been removed")
            else:
                print("Records doesn't exist")
        except ValueError:
            print("Invalid input")

while True:
    try:
        ch=int(input("What do you want to do:-\n1)Access menu\n2)Take a order\n3)Sales\n4)Quit"))
        if ch==1:
            print("Accessing Menu...")
            while True:
                try:
                    ch01=int(input("What do you want to do:-\n1)Add menu\n2)Display menu\n3)Search menu\n4)Modify menu\n5)Delete menu\n6)Quit"))
                    if ch01==1:
                        Add()
                    elif ch01==2:
                        Displayall(Menu)
                    elif ch01==3:
                        Select('Menu')
                    elif ch01==4:
                        Modify('Menu')
                    elif ch01==5:
                        Delete('Menu')
                    elif ch01==6:
                        print("Exiting...")
                        break
                    else:
                        print("Invalid Choice")
                except ValueError:
                    print("Invalid Input")
        elif ch==2:
            print("Accessing Order...")
            while True:
                try:
                    ch01=int(input("What do you want to do:-\n1)Place an order\n2)Display all orders\n3)Search order\n4)Modify order\n5)Delete order\n6)Quit"))
                    if ch01==1:
                        Place()
                    elif ch01==2:
                        Displayall(Orders)
                    elif ch01==3:
                        Select('Orders')
                    elif ch01==4:
                        Modify('Orders')
                    elif ch01==5:
                        Delete('Orders')
                    elif ch01==6:
                        print("Exiting...")
                        break
                    else:
                        print("Invalid Choice")
                except ValueError:
                    print("Invalid Input")
        elif ch==3:
            Select('Sales')
        elif ch==4:
            print("Quitting the program...")
            break
        else:
            print("Invalid Choice\nTry Again")
    except ValueError:
        print("Invalid Input")