import random
class Dominos:
    menu={
        "veg":{"margerita":129,"cheese_and_corn":169,"peppi_panner":260,"veg_loaded":210,"tomato_tangi":170},
        "non veg":{"pepper_barbeque":199,"non_veg_loaded":160,"chicken_sausage":200},
        "snacks":{"garlic_bread":199,"zingy":59,"chicken_cheese_balls":170},
        "desserts":{"choco_lava":100,"mousse cake":160},
        "drinks":{"coke":90,"pepsi":70,"sprite":50}
        

    }
    def __init__(self,name,email,phno):
        self.name = name      
        self.email=email        
        self.phno=phno
        self.login_status=False#to validate login status
        self.cart={}#to store order
        #MAIN PROGRAM
        while True:
            if  not self.login_status:
                print("------🍕WELCOME TO DOMINOS APP🍕------")
                print("Login")
                ch=input("Do You Want To Login(y/n): ").lower()
                if ch=="y":
                    self.login()
            if  self.login_status:
                print("User🙍:",self.name)
                print("Enter 1:Order")
                print("Enter 2:Show cart")
                print("Enter 3:Logout")
                choice=int(input("Enter Choice:"))
                if choice==1:
                    self.order()
                elif choice==2:
                    self.show_cart()
                elif choice==3:
                    self.logout()
                else:
                    print("Invalid Choice")    
    @staticmethod
    def validate_otp(value):
        while True:
            print("--------------------------")
            og_otp=random.randint(1000,9999)
            print(f"An otp is Send to {value}")
            print(f"Your Dominos otp is:{og_otp}")
            otp=int(input("Enter Otp:"))
            if otp==og_otp:
                print("Login Successfully✅")
                return True
            print("Incorrect otp Enter correct Otp...")
                
    def login(self):
        print("Enter 1:Login With phno ")
        print("Enter 2:Login With Email ")
        ch=int(input("Enter Choice: "))
        if ch==1:
            #phone no vaalidation
            phno=int(input("Enter Phone Number:"))
            if phno==self.phno:
                state=self.validate_otp(phno)#otp func
                self.login_status=state
            else:
                print("Invalid  Phone Number")
        elif ch==2:
            #email validation
            email=input("Enter Email:")
            if email==self.email:
                state=self.validate_otp(email)#otp func
                self.login_status=state
            else:
                print("Invalid email")
            
        else:
            print("Invalid Choice")

    def order(self):
        print("-----------DominosMenu-------------")
        for category in Dominos.menu:
            print(category)
        cat=input("Enter Category:")
        if cat in Dominos.menu:
            d=Dominos.menu[cat]
            for item in d:
                print(item,"----------------Rs",d[item])
            item=input("Enter Item:")
            if item in d:
                q=int(input("Enter Quantity:"))
                if item in self.cart:
                    self.cart[item]+=d[item]*q#var[key]=new val
                else:
                    self.cart[item]=d[item]*q#var[key]=new val
                print(f"{item} added to the Cart 🛒")
                print(self.cart)
            else:
                print(f"{item} is added to cart")    
        else:
            print(f"{cat} is not Available❌")
        
    def show_cart(self):
        print("-------Dominos Cart🛒--------")
        if self.cart!={}:
            total_bill=0
            for item in self.cart:
                total_bill+=self.cart[item]
                print(item,"---------------",self.cart[item])
            print("Total Bill Is:       Rs.",total_bill) 
        else:
            print("Cart is Empty😥") 
        if self.cart!={}:
            ch=input("Do You Want To Place Order?(y/n): ").lower()
            if ch=="y":
                print("Thank You For Placing Order😋 ")
                print("Your Order Will Arrive Soon🛵...")  
                self.cart={}    
    def logout(self):
        ch=input("Do You Want To Logout(y/n):").lower()
        if ch=="y":
            self.login_status=False
            print("logged out✅")
ob=Dominos("mohan","mohanachandran@2006gmail.com",8610488900)

