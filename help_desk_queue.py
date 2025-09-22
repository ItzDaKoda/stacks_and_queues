# Import the Node class you created in node.py
from node import Node

# Implement your Queue class here
class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, value):
        new_node = Node(value)
        if self.rear:
            self.rear.next = new_node
        self.rear = new_node
        if not self.front:
            self.front = new_node

    def dequeue(self):
        if not self.front:
            return None
        value = self.front.value
        self.front = self.front.next
        if not self.front:  # Queue became empty
            self.rear = None
        return value

    def peek(self):
        return self.front.value if self.front else None

    def print_queue(self):
        current = self.front
        while current:
            print(current.value)
            current = current.next


def run_help_desk():
    # Create an instance of the Queue class
    queue = Queue()

    while True:
        print("\n--- Help Desk Ticketing System ---")
        print("1. Add customer")
        print("2. Help next customer")
        print("3. View next customer")
        print("4. View all waiting customers")
        print("5. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            name = input("Enter customer name: ")
            queue.enqueue(name)
            print(f"{name} added to the queue.")
        elif choice == "2":
            served = queue.dequeue()
            if served:
                print(f"Helped {served}.")
            else:
                print("No customers in the queue.")
        elif choice == "3":
            next_customer = queue.peek()
            if next_customer:
                print(f"Next customer: {next_customer}")
            else:
                print("No customers waiting.")
        elif choice == "4":
            print("\nWaiting customers:")
            queue.print_queue()
        elif choice == "5":
            print("Exiting Help Desk System.")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    run_help_desk()

#Undo/Redo and Queue Design Rationale

#A stack is the correct choice for undo/redo functionality because of its Last-In,
#can be undone, the most recent action is always the first one that should be
#“undo” should remove the last character typed, not the first. A stack’s push and
#pop operations naturally model this requirement, making it the most efficient
#and intuitive choice for managing undo/redo operations.

#In contrast, a queue is better suited for the help desk ticketing system because
#of its First-In, First-Out (FIFO) behavior. Customers should be helped in the
#order they arrive, just like a real-world waiting line. The first customer who
#joins the queue should be the first one served. A queue ensures fairness and
#predictability, preventing newer arrivals from skipping ahead of customers who
#have been waiting longer.

#Our implementations differ from Python’s built-in lists in several ways. Python
#lists provide high-level, dynamic array functionality with direct indexing and a
#variety of built-in methods. By contrast, our stack and queue rely on a custom
#Node class and pointers, simulating the lower-level mechanics of linked data
#structures. This approach requires explicit pointer manipulation to link nodes
#together. For example, when enqueuing in the queue, we must update both the
#rear node’s pointer and possibly the front if the structure was empty. These
#operations highlight how data flows through memory and reinforce the difference
#between logical operations (push, pop, enqueue, dequeue) and the underlying
#mechanics of connecting nodes. Unlike lists, our structures provide predictable
#O(1) insertion and removal without resizing overhead, but lack random access.