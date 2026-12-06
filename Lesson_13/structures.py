"""Reusable data structures from earlier Python lessons."""


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, value):
        node = Node(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def pop_front(self):
        if self.head is None:
            raise IndexError("pop from empty linked list")
        value = self.head.value
        self.head = self.head.next
        self.size -= 1
        if self.head is None:
            self.tail = None
        return value

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.value
            current = current.next

    def __len__(self):
        return self.size


class Stack:
    def __init__(self):
        self._items = LinkedList()

    def push(self, value):
        node = Node(value)
        node.next = self._items.head
        self._items.head = node
        if self._items.tail is None:
            self._items.tail = node
        self._items.size += 1

    def pop(self):
        return self._items.pop_front()

    def is_empty(self):
        return len(self._items) == 0


class Queue:
    def __init__(self):
        self._items = LinkedList()

    def enqueue(self, value):
        self._items.append(value)

    def dequeue(self):
        return self._items.pop_front()

    def is_empty(self):
        return len(self._items) == 0


class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if self.root is None:
            self.root = TreeNode(value)
        else:
            self._insert(self.root, value)

    def _insert(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = TreeNode(value)
            else:
                self._insert(node.left, value)
        elif value > node.value:
            if node.right is None:
                node.right = TreeNode(value)
            else:
                self._insert(node.right, value)

    def inorder(self, reverse=False):
        values = []
        self._inorder(self.root, values, reverse)
        return values

    def _inorder(self, node, values, reverse):
        if node is None:
            return
        first, second = (node.right, node.left) if reverse else (node.left, node.right)
        self._inorder(first, values, reverse)
        values.append(node.value)
        self._inorder(second, values, reverse)
