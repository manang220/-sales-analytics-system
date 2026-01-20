Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
import pandas as pd

df= pd.read_csv(
    'sales_data.txt",
    sep="|",
    dtype=str
    )
print(df.head())


df["quantity"]=pd.to_numeric(df['quantity"],errors="coerce")

                                df["UnitPrice"]
                                .str.replace(",","",regex=False)
                                .astype(float)
                                )
df=df[df["quantity"]>0]
                             df=df[df["UnitPrice"]>0]

                             df=df.dropna(subset=["CustomerID"])
                             df["Region"]=df["Region"].fillna("Unknown")

                             df["ProductName"]=(
                                 df["ProductName"]
                                 .str.lower()
                                 .str.strip()
                                 )

                             df=df[df["TransactionsID"].str.match(r"^T\d+$")]

                             df["Date"]=pd.to_datetime(df["Date"], errors="coerce")

                             df["TotalAmount"]=df["Quantity"]*df["UnitPrice"]

                             print(df.info())
                             print(df.describes())

                             df.to_csv("saels_cleaned.csv",index=false)
