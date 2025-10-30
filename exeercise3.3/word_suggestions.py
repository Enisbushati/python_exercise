# a simple linear search for words suggestions based on a given prefix
# it is okay to use the linear search while the list we have to go through is small
'''
words = ["apple", "banana", "balerina", "grape", "orange", "watermelon",
         "kiwi", "strawberry", "blueberry", "peach", "mango"]

prefix = input("Enter a prefix :")

sugestions = [word for word in words if word.startswith(prefix)]

print("Word suggestions:", sugestions)
if not sugestions:
    print("No suggestions found.")
'''
# A more efficient approach using a trie data structure for word suggestions using binary search
import bisect

words = ["apple", "banana", "balerina", "grape", "orange", "watermelon",
         "kiwi", "strawberry", "blueberry", "peach", "mango"]
words.sort()  # Ensure the list is sorted for binary search
prefix = input("Enter a prefix :")

start_index = bisect.bisect_left(words, prefix)
end_prefix = prefix + "{ "
end_index = bisect.bisect_left(words, end_prefix)

suggestions = words[start_index:end_index]
print("Word suggestions:", suggestions)
if not suggestions:
    print("No suggestions found.")
