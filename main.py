# category-wise price comparator
# A simple program to compare product prices across different stores
#--------------poduct price database-------------
product={
    "mobile":{
        "amazon":14999,
        "Flipkart":14750,
        "messho":15300,
        "Reliance Digital":15000
    },
    "laptop":{
        "amazon":45999,
        "flipkart":46500,
        "messho":47000,
        "Reliance Digital":46000
    },
    "headphones":{
        "amazon":799,
        "flipkart":750,
        "meesho":620,
        "reliance digital":760
    },
    "smartwatch":{
        "amazon":1999,
        "flipkart":1850,
        "meesho":2100,
        "Reliance Digital":1950
    }
}
#-----------------Input Module----------------------
product_name= input("Enter product name (mobile/laptop/headphones/smartwatch):").lower()

#------------check if product exists-----------------
if product_name not in product:
    print("\nProduct not found in database!")
    print("Available product are:",",".join(products.keys()))
else:
    print("\nComparing prices for:", product_name.capitalize())
    print("--------------------------------------------------")

    #fetch prices
    price_list= product[product_name]

    #---------display price-----------
    for store, price in price_list.items():
        print(f"{store}: Rs{price}")

    #----------Find Best Price---------
    best_store= min(price_list, key=price_list.get)
    best_price= price_list[best_store]

    print("\n--------------------------------------")
    print(f"Best Deal: {best_store} offers the lowest price at Rs{best_price}")

    #-----------Calculate Savings----------------
    print("\nSavings Compared to other Stores:")
    for store, price in price_list.items():
        if store != best_store:
            print(f"{store}: You save Rs{price - best_price}")
    
    
