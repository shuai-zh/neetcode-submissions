class ListNode:
    def __init__(self,value,left= None, right = None):
        self.val = value
        self.left = left
        self.right = right


class MyHashSet:

    def __init__(self):
        self.ld = ListNode(-1)

        

    def add(self, key: int) -> None:
        
        left = self.ld
        while left.right and left.right.val < key:
            left = left.right
        print(left.val,key)
        if left.right and left.right.val == key:
            print(key)
            return
        new = ListNode(key)
        pre_right = left.right
        left.right = new
        new.left = left
        new.right = pre_right
        if pre_right:
            pre_right.left = new
            
        

    def remove(self, key: int) -> None:
        left = self.ld.right
        while left and left.val < key:
            left = left.right
        
        if left and left.val == key:
            pre_left = left.left
            pre_right = left.right
            pre_left.right = pre_right
            if pre_right:
                pre_right.left = pre_left

        

    def contains(self, key: int) -> bool:
        left = self.ld.right
        while left and left.val < key:
            left = left.right
        
        if left and left.val == key:
            return True
        else:
            return False
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)