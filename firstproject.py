import json
import random 
import string
from pathlib import Path



class Bank:
        database = 'data.json'
        data = []
        try: 
            if Path(database).exists ():
            
                with open(database) as fs:
                    data = json. loads (fs.read())
            else:
                print("no such file exist")
        except Exception as err:
            print(f"an exception occured as {err}")
            
        @classmethod
        def __update(cls):
            with open(cls.database,'w') as fs:
                fs.write(json.dumps(cls.data)) 

        @classmethod
        def __accountgenerate(cls):
            alpha = random.choices(string.ascii_letters,k = 3)
            num = random.choices(string.digits,k = 3)
            spchar = random.choices("!@#$%^&*",k = 1)
            id = alpha +num + spchar
            random.shuffle(id)
            return"".join(id)
        


        def createaccount(self):
            info = {
                "name":input("tell your name:-"),
                "age" :int(input("tell me youre age:-")),
                "email":input("tell em your email:-"),
                "pin": int(input("tell your pin:-")),
                "A/C no.": Bank.__accountgenerate(),
                "balance" :0

            }

            if info['age'] < 18 or len(str()):
                print("sorry you cannot your account")
            else:
                print("account has been created successfullu")
                for i in info:
                    print(f"{i}:{info[i]}")
                print("plese note down your account number")
                Bank.data.append(info)

                
                Bank.__update()

        def depositmoney(self):
            accnumber = input("please tell your accnumber")  
            pin = int(input("please tell your pin as well"))

            userdata = [i for i in Bank.data if i ['A/C no.'] == accnumber and i['pin']== pin]

            if userdata == False:
                print("sorry no data found")
            else:
                amount = int(input("how much you want to deposite"))
                if amount > 10000 or amount <=0 :
                    print("sorry the amount is too much you can deposite below 10000 or above 0  ")

                else:
                    userdata[0]['balance'] += amount
                    Bank.__update()
                    print('amount deposite successfully')


        def withdrawmoney(self):
                    accnumber = input("please tell your accnumber")  
                    pin = int(input("please tell your pin as well"))

                    userdata = [i for i in Bank.data if i ['A/C no.'] == accnumber and i['pin']== pin]

                    if userdata == False:
                        print("sorry no data found")
                    else:
                        amount = int(input("how much you want to withdraw"))
                        if userdata[0]['balance'] < amount:
                            print("sorry you don't have that much money  ")

                        else:
                            userdata[0]['balance'] -= amount
                            Bank.__update()
                            print('amount withdrew successfully')

        def showdetails(self):

            accnumber = input("please tell your accnumber: ")
            pin = int(input("please tell your pin as well: "))

            userdata = [i for i in Bank.data if i['A/C no.'] == accnumber and i['pin'] == pin]

            if len(userdata) == 0:
                print("Invalid account number or pin")
                return

            print("your information are \n")

            for i in userdata[0]:
                print(f"{i} : {userdata[0][i]}")


        def updatedetails(self):

            accnumber = input("please tell your accnumber: ")
            pin = int(input("please tell your pin as well: "))

            userdata = [i for i in Bank.data if i['A/C no.'] == accnumber and i['pin'] == pin]

            if not userdata:
                print("no such user found")

            else:
                print("you cannot change the age, A/C no. or balance")
                print("fill the details for change or leave it empty if no change")

                newdata = {
                    "name": input("please tell new name or press enter: "),
                    "email": input("please tell new email or press enter: "),
                    "pin": input("please tell your new pin or press enter: ")
                }

                if newdata["name"] == "":
                    newdata["name"] = userdata[0]['name']

                if newdata["email"] == "":
                    newdata["email"] = userdata[0]['email']

                if newdata["pin"] == "":
                    newdata["pin"] = userdata[0]['pin']
                else:
                    newdata["pin"] = int(newdata["pin"])

                newdata['age'] = userdata[0]['age']
                newdata['A/C no.'] = userdata[0]['A/C no.']
                newdata['balance'] = userdata[0]['balance']

                for i in newdata:
                    if newdata[i] != userdata[0][i]:
                        userdata[0][i] = newdata[i]

                Bank.__update()
                print("details updated successfully")




        def delete(self):

            accnumber = input("please tell your accnumber: ")
            pin = int(input("please tell your pin as well: "))

            userdata = [i for i in Bank.data if i['A/C no.'] == accnumber and i['pin'] == pin]
            
            if userdata == False:
                print("sorry no such data exist")

            else:
                check = input("press y if you actually want tod delete account or press n ")    
            

            





user = Bank()
print("press 1 for creating an account")
print("press 2 for depositing the money in the bank")
print("press 3 for withdrawing the money")
print("press 4 for details")
print("press 5 for updating details")
print("press 6 for deleting your account")

check = int(input("tell your response :- "))

if check == 1:
    user.createaccount()

if check == 2:
    user.depositmoney()   

if check == 3 :
    user.withdrawmoney()    

if check == 4 :
    user.showdetails()  

if check == 5:
    user.updatedetails()  

if check == 6:
    user.delete()