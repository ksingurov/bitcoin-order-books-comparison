import json
from itertools import accumulate
from decimal import Decimal
# import numpy as np

bid_size = Decimal("0.2")

with open("ask-side-coinbase-BTC-USD.json", 'r') as f:
    data = json.load(f)

# print(data)

# [ ] create column for size cumsum
# [ ] check where cumsum reaches threshold
# [ ] keeps elemenents only where cumsum is lower or breached (last)
# [ ] calculate size per each element
#   - for all except last -> ask size
#   - for last -> bid size - previous cumsum
# [ ] calculate amount = "size per each element" x price


data = [list(map(Decimal, row)) for row in data]

# sizes = [d[1] for d in data]
# cumsum = list(accumulate(sizes))
# for d, cum in zip(data, cumsum):
#     d.append(cum)
# new = []
# for i, d in enumerate(data):
#     # if (d[-1] < bid_size) or (data[i-1][-1] < bid_size <= data[i][-1]):
#     if d[-1] < bid_size:
#         new.append(d)
#     elif data[i-1][-1] < bid_size <= data[i][-1]:
#         new.append(d)
#     else:
#         break

# # for d in data:
# #     print(d)
# for d in new:
#     print(d)

new_data = []
previous_cumsum = 0
for i, d in enumerate(data):
    new = d
    new.append(d[-1] + previous_cumsum)
    if (new[-1] < bid_size) or (previous_cumsum < bid_size <= new[-1]):
        new_data.append(new)
    else:
        break
    previous_cumsum = new[-1]
if len(new_data) > 1:
    for i, d in enumerate(new_data):
        if i == len(new_data) - 1:
            d.append(bid_size - new_data[-2][-2])
        else:
            d.append(d[1])
else:
    new_data.append(bid_size)




for d in new_data:
    print(d)




# def get_quote()