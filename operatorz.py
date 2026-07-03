# price=[354,600,560,1200]
# diccounted_price=sum(price)
# actual_price=(13/100)*sum(price)
# Final_price=diccounted_price-actual_price
# print(Final_price)

post_likes={
    "post1":120,
    "post2":130,
    "post3":30,
    "post4":200   
}

print(max(post_likes.values()))
print(min(post_likes.values()))
print(sum(post_likes.values())/len(post_likes))