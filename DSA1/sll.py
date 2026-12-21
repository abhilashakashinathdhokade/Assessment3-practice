class Node:
    def __init__(self,pid,name,qty,price):
        self.pid=pid
        self.name=name
        self.qty=qty
        self.price=price
        self.next=None


class SLL:
    def __init__(self):
        self.head=None

    def add(self,pid,name,qty,price):
        newnode=Node(pid,name,qty,price)
        if self.head is None:
            self.head=newnode
        else:
            temp=self.head    
            while temp.next is not None:
                temp=temp.next
                temp.next=newnode


s=SLL()
s.add(1,"laptop",4,50000)
s.add(2,"mobile",3,20000)
s.add(3,"ipad",2,100000)


