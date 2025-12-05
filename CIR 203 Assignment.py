class Node:
    def __init__(self, data):
        self.data = data  
        self.next = None  

class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, name, admission, grades):
        new_data = {
            "Name": name,
            "Admission": admission,
            "Grades": grades 
        }
        new_node = Node(new_data)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

    def display(self):
        current = self.head
        while current:
            print(current.data)
            current = current.next


students = LinkedList()

students.insert("Samwel", "ADM001", {"Math": 85, "Science": 90, "History": 78})
students.insert("Justus", "ADM002", {"Math": 70, "Science": 88, "History": 82})
students.insert("Zephania", "ADM003", {"Math": 92, "Science": 95, "History": 89})

students.display()