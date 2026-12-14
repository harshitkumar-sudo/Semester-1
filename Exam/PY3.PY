import pandas as pd
# import numpy as np

# mat = (np.random.rand(2,2))
# print (mat)
# # print (mat.shape)
# # print (mat.dtype, type(mat))

data = {
    "Name": ["Amit", "Sara", "John"],
    "Age": [21, 22, 20],
    "Marks": [88, 92, 79]
}
df = pd.DataFrame(data)
print(df)
