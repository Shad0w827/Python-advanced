#Pandas

#Data manipulation any analysis

#--> Series: One dimensional array(like a single column)
#-> Dataframes: two dimensional array(like multiple columns)

# import pandas as pd
# data = {"Name":["Paarth","Utsav"],"age":[13,25]}
# df = pd.DataFrame(data)
#print(df)

# Year    Male         Female
# 2000  12000000  11500000
# 2005  13000000  12500000
# 2010  14000000  13500000
# 2015  15000000  14500000
# 2020  16000000  15500000

# import pandas as pd
# data = {"Year":[2000,2005,2010,2015,2020],"Male":[12000000,13000000,14000000,15000000,16000000],"Female":[11500000,12500000,13500000,14500000,15500000]}
# df = pd.DataFrame(data)
# print(df)

import pandas as ez
df = ez.read_csv("dataset.csv")
# print(df)
# print(df.head())
# print(df["name"])
# print(df[df["age"]>23])
# print(df[df["department"] == "it"])
df["salary"] = [10000,20000,30000,40000,50000,60000]
# print(df)
print(df[df["salary"]<30000])