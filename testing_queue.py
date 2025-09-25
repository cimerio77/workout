import queue


# q = queue.Queue()
#
# for x in range(10):
#     q.put(x)
#
#
# for x in range(10):
#     print(q.get())


# q = queue.LifoQueue()      #last in is the first out
#
# for x in range(10):
#     q.put(x)
#
#
# for x in range(10):
#     print(q.get())

q = queue.PriorityQueue()      #last in is the first out

q.put((3, 'paulo vitor'))
q.put((1, 'lira'))
q.put((2, 'fernando'))
q.put((4, 'suguino'))

while not q.empty():
    print(q.get())
