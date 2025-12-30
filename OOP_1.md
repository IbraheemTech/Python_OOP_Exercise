Overview

This Python program models a simple bank account using object-oriented programming principles. It demonstrates how classes, objects, methods, and core OOP concepts like encapsulation, abstraction, and polymorphism work in practice.



| Term              | Definition                         | Example in Program                                      |
| ----------------- | ---------------------------------- | ------------------------------------------------------- |
| Class             | Blueprint for objects              | `BankAccount`                                           |
| Object            | Instance of a class                | `acct1`, `acct2`                                        |
| Constructor       | Initializes new objects            | `__init__()`                                            |
| Method            | Function inside a class            | `deposit()`, `withdraw()`, `check_balance()`            |
| Instance Variable | Object-specific data               | `self.balance`, `self.name`                             |
| Encapsulation     | Hiding internal state              | `balance` accessed via methods                          |
| Abstraction       | Hiding complexity                  | `withdraw()` hides subtraction logic                    |
| Polymorphism      | Same interface, different behavior | `withdraw()` behaves differently for `acct1` vs `acct2` |
| `self`            | Refers to current object           | `self.balance`                                          |
| Arguments         | Inputs to methods / constructor    | `amount` in `deposit(amount)`                           |








1. Classes

A class is a blueprint for creating objects. It defines:

Attributes (instance variables) → store data about the object

Methods (functions inside a class) → define behaviors

class BankAccount:
    def __init__(self, account_number, name, balance=0):
        self.account_number = account_number
        self.name = name
        self.balance = balance
BankAccount is the class

__init__ is the constructor (special method to initialize new objects)

account_number, name, and balance are instance variables unique to each account

2. Objects

An object is an instance of a class — a real “thing” created using the class blueprint.

acct1 = BankAccount("123456", "John Doe", 1000)
acct2 = BankAccount("2345", "Jane Smith", 500)


acct1 and acct2 are objects of type BankAccount

Each object has its own copy of account_number, name, and balance

3. Methods (Class Functions)

Methods define behaviors for objects. They can:
Access instance variables using self
Accept arguments to perform operations
Return values or print output
Example:

def deposit(self, amount):
    self.balance += amount
    print(f"Deposited {amount}")


self → refers to the current object

amount → method argument

self.balance → accesses the object's instance variable

Calling a method:

acct1.deposit(200)
Calls deposit for the object acct1
Updates acct1’s balance only
acct2 is unaffected

4. Encapsulation

Encapsulation is the concept of hiding internal data and only exposing necessary methods.
Instance variables like balance are encapsulated in the class
Direct modification can be prevented by convention (_balance) or property decorators
Controlled access happens via methods like deposit() and withdraw()
Example:
acct1.withdraw(400)
acct1.deposit(200)

User does not directly modify balance outside the class
Class methods handle validation (e.g., sufficient funds)

5. Abstraction

Abstraction hides complexity and exposes only necessary details to the user.
Users don’t need to know how the balance is stored or updated
They simply call deposit(amount) or withdraw(amount)
The class handles the internal logic

Example:

acct2.withdraw(400)

The user does not know how subtraction is handled internally
Abstraction allows working at a higher conceptual level

6. Polymorphism

Polymorphism allows objects to use the same interface but behave differently.
In Python, methods can be overridden or can handle different argument types
Example in this program (simple form):

acct1.withdraw(400)
acct2.withdraw(400)

Same method withdraw()
Behaves differently depending on the object’s balance
acct1: balance sufficient → withdrawal succeeds
acct2: balance may be insufficient → prints “Insufficient funds”

7. Constructor (__init__) and self

__init__ → automatically called when creating an object
Initializes instance variables
self → refers to the current object and allows accessing instance variables
def __init__(self, account_number, name, balance=0):
    self.account_number = account_number
    self.name = name
    self.balance = balance

8. Arguments and Instance Variables

Arguments → passed when calling methods or constructors (e.g., "123456", "John Doe", 1000)
Instance variables → stored in self for each object (self.balance)
acct1 = BankAccount("123456", "John Doe", 1000)
"123456" → account_number
"John Doe" → name
1000 → balance

9. Calling Methods

Syntax:

object.method(arguments)

Example:
acct1.check_balance()
acct1.deposit(200)
acct2.withdraw(400)


Calls the method for a specific object
self inside the method automatically refers to that object


This is also something you should know:


# Accessing instance variables outside the class

Once you have an object (instance), you can access its variables directly:

acct1 = BankAccount("123456", "John Doe", 1000)

print(acct1.balance)          # 1000
print(acct1.name)             # John Doe
print(acct1.account_number)   # 123456



Direct access like acct1.balance is allowed in Python, but in real-world OOP, it's better to hide internal data.

You can make variables “protected” by convention:

self._balance   # underscore indicates "protected" → should not be accessed directly

Or fully private (name mangling):

self.__balance  # double underscore → harder to access outside


Then you provide methods to access or modify the variable safely:

class BankAccount:
    def __init__(self, balance=0):
        self.__balance = balance   # private
    def get_balance(self):
        return self.__balance  

acct = BankAccount(500)
print(acct.get_balance())       # 500
# print(acct.__balance)         # ❌ ERROR: cannot access directly


| Where         | How to access     | Notes                                       |
| ------------- | ----------------- | ------------------------------------------- |
| Inside class  | `self.variable`   | Normal, always works                        |
| Outside class | `object.variable` | Works, but may break encapsulation          |
| Private       | `self.__variable` | Use getter/setter methods to access outside |
| Protected     | `self._variable`  | By convention, access carefully             |
