class Locker:
    
    def __init__(self, name, pin):
        self.name = name
        self.__pin = pin
        self.__closed = True
        self.__wrong = 0
    
    def get_wrong(self):
        return self.__wrong
    def is_closed(self):
        return self.__closed
    def __stuck(self):
        return self.__wrong >=3
    def is_stuck(self):
        return self.__stuck()
    def close(self):
        if self.is_stuck():
            print("Locker stuck.")
            return
        if self.is_closed():
            print("Already closed.")
            return
        self.__closed = True
        print("Closed.")
    def set_pin(self, pin):
        if self.is_closed():
            print("Cannot change pin.")
            return
        self.__pin = pin
        print("Pin changed.")
    def __str__(self):
        if self.is_stuck(): state = "stuck"
        elif self.is_closed(): state = "closed"
        else: state = "open"
        return f"Locker {self.name}: {state}"
    def open(self, pin):
        if self.is_stuck(): print("Locker stuck.")
        elif not self.is_closed(): print("Already open.")
        elif not self.__pin == pin: 
            self.__wrong += 1
            print("Wrong Pin.")
            if self.is_stuck(): print("Locker stuck.")
        else: 
            self.__closed = False
            self.__wrong = 0
            print("Open.")

box = Locker ("A12" , 4410)
print ( box )
print ( box . is_closed () )
print ( box . get_wrong () )
print ( box . is_stuck () )
box . close ()
box . set_pin (1000)
print ( box )

box . open (1111)
print ( box . get_wrong () )
box . open (2222)
print ( box . get_wrong () )
box . open (4410)
print ( box )
print ( box . get_wrong () )
print ( box . is_closed () )
box . set_pin (5500)
box . open (5500)
box . close ()
print ( box )
box . open (4410)
box . open (1234)
box . open (9999)
print ( box . is_stuck () )
print ( box )
box . open (5500)
box . close ()
box . set_pin (1)
