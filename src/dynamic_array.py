# the idea is to have a simple dynamic allocated static size array

# algo will be simple only we have a static size array, with first element holding the current filled size, second holding the capacity
# when the size matches capacity, and a new element is to be added reallocate
