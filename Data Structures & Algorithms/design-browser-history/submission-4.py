class Visit:
    def __init__(self,url):
        self.prev = None
        self.url = url
        self.next = None

class BrowserHistory:

    def __init__(self, homepage: str):
        self.current = Visit(homepage)

    def visit(self, url: str) -> None:
        node = Visit(url)
        
        node.prev = self.current
        self.current.next = node
        self.current = node


    def back(self, steps: int) -> str:
        while self.current.prev != None and steps > 0:
            self.current = self.current.prev
            steps = steps - 1
        return self.current.url

    def forward(self, steps: int) -> str:
        while self.current.next != None and steps > 0:
            self.current = self.current.next
            steps = steps - 1
        return self.current.url


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)