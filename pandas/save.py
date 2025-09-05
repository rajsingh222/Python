import pandas as pd

data={
    "Name":['Raj','Aman'],
            "Age":[10,20]
}

df=pd.DataFrame(data)
print(df)

df.to_csv("output.csv",index=False)

print(df.head())