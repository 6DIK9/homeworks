def filter_orders(orders: list, target_status: str) -> list:
    order = []
    for i in orders:
        if target_status in i and i[0].startswith("#") and i[1]!="" and i[2]>0:
            order.append(i)
    return order
orders = [
    ("#101", "Aziz", 120, "new"),
    ("#102", "Laylo", 0, "new"),
    ("#103", "Jasur", 500, "processing"),
    ("A104", "Madina", 700, "new"),
    ("#105", "", 350, "delivered"),
    ("#106", "Kamola", 200, "delivered")
]

print(filter_orders(orders, "delivered"))
# Output: [("#101", "Aziz", 120, "new")]
