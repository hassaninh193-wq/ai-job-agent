from queue import Queue


class TaskQueue:

    def __init__(self):
        self.queue = Queue()

    def add(self, task):
        self.queue.put(task)

    def next(self):
        if self.queue.empty():
            return None

        return self.queue.get()

    def size(self):
        return self.queue.qsize()

    def empty(self):
        return self.queue.empty()
