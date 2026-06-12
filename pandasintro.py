import pandas as pd 


# 1. Create a simple dictionary with data
data = {
    "Product": ["Laptop", "Mouse", "Monitor", "Keyboard"],
    "Price": [1200, 25, 300, 75],
    "Stock": [5, 20, 10, 15],
}

# 2. Convert the dictionary into a Pandas DataFrame
df = pd.DataFrame(data)

# 3. Display the DataFrame
print("--- Product Inventory ---")
print(df)
print("\n--- Summary Statistics ---")
print(f"Average Product Price: ${df['Price'].mean():.2f}")
# two types of data structures in pandas python  series and data frame

s = pd.Series([12,33,44,55,21,33,44])
print(s)
