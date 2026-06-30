import pandas as pd

# Read the dataset
df = pd.read_excel("Dataset for Data Analytics.xlsx")

# Uncomment these lines whenever you want to inspect the dataset
# print(df.head())
# print(df.shape)
# print(df.columns)
# print(df.info())

# Handle missing values
df["CouponCode"] = df["CouponCode"].fillna("No Coupon")

# Check missing values
# print(df.isnull().sum())

# Check duplicate records
# print(df.duplicated().sum())

# Dataset summary
# pd.set_option('display.max_columns', None)
# pd.set_option('display.width', None)
# print(df.describe(include='all'))

# Check outliers for Quantity
print("Quantity Checking")

Q1 = df["Quantity"].quantile(0.25)
Q3 = df["Quantity"].quantile(0.75)
IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[(df["Quantity"] < lower) | (df["Quantity"] > upper)]

print("Q1 =", Q1)
print("Q3 =", Q3)
print("IQR =", IQR)
print("Lower Limit =", lower)
print("Upper Limit =", upper)
print("Number of Outliers =", len(outliers))

# Check outliers for UnitPrice
print("\nUnit Price Checking")

Q1 = df["UnitPrice"].quantile(0.25)
Q3 = df["UnitPrice"].quantile(0.75)
IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[(df["UnitPrice"] < lower) | (df["UnitPrice"] > upper)]

print("Q1 =", Q1)
print("Q3 =", Q3)
print("IQR =", IQR)
print("Lower Limit =", lower)
print("Upper Limit =", upper)
print("Number of Outliers =", len(outliers))

# Check outliers for ItemsInCart
print("\nItems In Cart Checking")

Q1 = df["ItemsInCart"].quantile(0.25)
Q3 = df["ItemsInCart"].quantile(0.75)
IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[(df["ItemsInCart"] < lower) | (df["ItemsInCart"] > upper)]

print("Q1 =", Q1)
print("Q3 =", Q3)
print("IQR =", IQR)
print("Lower Limit =", lower)
print("Upper Limit =", upper)
print("Number of Outliers =", len(outliers))

# Check outliers for TotalPrice
print("\nTotal Price Checking")

Q1 = df["TotalPrice"].quantile(0.25)
Q3 = df["TotalPrice"].quantile(0.75)
IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[(df["TotalPrice"] < lower) | (df["TotalPrice"] > upper)]

print("Q1 =", Q1)
print("Q3 =", Q3)
print("IQR =", IQR)
print("Lower Limit =", lower)
print("Upper Limit =", upper)
print("Number of Outliers =", len(outliers))

# Display outlier records
# print(outliers)

# Display selected outlier columns
# print(outliers[["OrderID", "Product", "Quantity", "UnitPrice", "TotalPrice"]])

# Feature 1: OrderSuccess
df["OrderSuccess"] = df["OrderStatus"].replace({
    "Delivered": "Successful",
    "Cancelled": "Unsuccessful",
    "Processing": "In Progress",
    "Shipped": "In Progress",
    "Pending": "In Progress"
})

# print(df[["OrderStatus", "OrderSuccess"]].head(10))
# print(df["OrderSuccess"].value_counts())

# Feature 2: CouponUsed
df["CouponUsed"] = df["CouponCode"].apply(
    lambda x: "Yes" if x != "No Coupon" else "No"
)

# Feature 3: HighValueOrder
average_price = df["TotalPrice"].mean()

df["HighValueOrder"] = df["TotalPrice"].apply(
    lambda x: "Yes" if x > average_price else "No"
)

# Save the cleaned dataset
df.to_excel("Cleaned_Ecommerce_Dataset.xlsx", index=False)
