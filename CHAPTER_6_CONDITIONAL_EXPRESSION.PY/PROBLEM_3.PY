'''A SPAM COMMENT IS DEFINED AS A TEXT CONTAINNING FOLLOWING KEYWORDS: 
"make a lot of money", "buy now", "click here", "subscribe to this channel".
WAP TO DETECT THESE SPAMS.'''

p1 = "make a lot of money"
p2 = "buy now"
p3 = "click here"
p4 = "subscribe to this channel"

text = input("Enter the text: ")
if (p1 in text) or (p2 in text) or (p3 in text) or (p4 in text):
    print("This is a spam comment.")
else:
    print("This is not a spam comment.")