class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class Stack:
    def __init__(self):
        self.top=None


    def push(self,data):
        new_node=Node(data)
        new_node.next=self.top
        self.top=new_node

    def pop(self):
        if self.top is None:
            print("stack is empty")
            return None
        else:
            self.top=self.top.next

    def peek(self):
        if self.top is None:
            print("stack is empty")
        else:
            print("top-",self.top)

    def display(self):
        if self.top is None:
            print("stack is empty")                    
        else:
            temp=self.top
            print(temp.data)
            temp=temp.next

    S=Stack()
    s1=stack(1)
    s1.diplay()







                


        