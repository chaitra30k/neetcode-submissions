class ListNode:
    def __init__(self, val, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next

class BrowserHistory:

    def __init__(self, homepage: str):
        self.curr=ListNode(homepage)

    def visit(self, url: str) -> None:
        temp=ListNode(url)
        temp.prev=self.curr
        self.curr.next=temp
        self.curr=temp


    def back(self, steps: int) -> str:
        while self.curr.prev and steps>0:
            self.curr=self.curr.prev
            steps-=1
        return self.curr.val

    def forward(self, steps: int) -> str:
        while self.curr.next and steps>0:
            self.curr=self.curr.next
            steps-=1
        return self.curr.val