# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware

# app = FastAPI()
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )


# # -----------------------------
# # PRICE LIST
# # -----------------------------
# PRICES = {
#     "Grapes": 20,
#     "strawberry": 15,
#     "pineapple": 30,
#     "orange": 10
# }

# # -----------------------------
# # CURRENT CART STORAGE
# # -----------------------------
# fruit_count = {
#     "grapes": 0,
#     "strawberry": 0,
#     "pineapple": 0,
#     "orange": 0
# }

# # -----------------------------
# # HOME ROUTE
# # -----------------------------

# @app.get("/")
# def home():
#     return {
#         "message": "Fruit Billing API Running"
#     }

# # -----------------------------
# # ADD ITEM
# # -----------------------------
# @app.post("/add_item")
# def add_item(data: dict):

#     fruit = data.get("fruit")

#     if not fruit:
#         return {
#             "success": False,
#             "error": "Fruit name missing"
#         }

#     fruit = fruit.strip().lower()

#     if fruit in fruit_count:

#         fruit_count[fruit] += 1

#         total = 0
#         for item, count in fruit_count.items():
#             total += count * PRICES[item]

#         return {
#             "success": True,
#             "message": f"{fruit} added",
#             "fruit": fruit,
#             "count": fruit_count[fruit],
#             "cart": fruit_count,
#             "total_amount": total
#         }

#     return {
#         "success": False,
#         "error": "Unknown fruit",
#         "received": fruit,
#         "allowed_fruits": list(fruit_count.keys())
#     }

# # -----------------------------
# # GET CURRENT STATUS
# # -----------------------------
# @app.get("/status")
# def status():

#     total = 0

#     for fruit, count in fruit_count.items():
#         total += count * PRICES[fruit]

#     return {
#         "cart": fruit_count,
#         "total_amount": total
#     }
# # -----------------------------
# # BILL NUMBER STORAGE
# # -----------------------------
# bill_no = 1000

# # -----------------------------
# # CREATE FINAL BILL
# # -----------------------------
# @app.post("/create_bill")
# def create_bill():

#     global bill_no

#     total = 0
#     items = {}

#     # Calculate totals
#     for fruit, count in fruit_count.items():

#         if count > 0:

#             item_total = count * PRICES[fruit]

#             items[fruit] = {
#                 "quantity": count,
#                 "unit_price": PRICES[fruit],
#                 "total_price": item_total
#             }

#             total += item_total

#     # Increment bill number
#     bill_no += 1

#     # Final bill response
#     final_bill = {
#         "bill_no": bill_no,
#         "items": items,
#         "grand_total": total
#     }

#     # Reset cart for next customer
#     for fruit in fruit_count:
#         fruit_count[fruit] = 0

#     return final_bill

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# PRICE LIST
# -----------------------------

PRICES = {
    "grapes": 20,
    "strawberry": 15,
    "pineapple": 30,
    "orange": 10,
    "pear": 20
}

# -----------------------------
# CURRENT CART STORAGE
# -----------------------------

fruit_count = {fruit: 0 for fruit in PRICES}

# -----------------------------
# BILL NUMBER STORAGE
# -----------------------------

bill_no = 1000

# -----------------------------
# HOME ROUTE
# -----------------------------

@app.get("/")
def home():
    return {
        "message": "Fruit Billing API Running"
    }

# -----------------------------
# ADD ITEM
# -----------------------------

@app.post("/add_item")
def add_item(data: dict):

    fruit = data.get("fruit")

    if not isinstance(fruit, str) or not fruit.strip():
        return {
            "success": False,
            "error": "Valid fruit name required"
        }

    fruit = fruit.strip().lower()

    if fruit not in fruit_count:
        return {
            "success": False,
            "error": "Unknown fruit",
            "received": fruit,
            "allowed_fruits": list(fruit_count.keys())
        }

    fruit_count[fruit] += 1

    total = 0

    for item, count in fruit_count.items():
        total += count * PRICES[item]

    return {
        "success": True,
        "message": f"{fruit} added",
        "fruit": fruit,
        "count": fruit_count[fruit],
        "cart": fruit_count.copy(),
        "total_amount": total
    }

# -----------------------------
# GET CURRENT STATUS
# -----------------------------

@app.get("/status")
def status():

    total = 0

    for fruit, count in fruit_count.items():
        total += count * PRICES[fruit]

    return {
        "cart": fruit_count.copy(),
        "total_amount": total
    }

# -----------------------------
# CREATE FINAL BILL
# -----------------------------

@app.post("/create_bill")
def create_bill():

    global bill_no

    total = 0
    items = {}

    for fruit, count in fruit_count.items():

        if count > 0:

            item_total = count * PRICES[fruit]

            items[fruit] = {
                "quantity": count,
                "unit_price": PRICES[fruit],
                "total_price": item_total
            }

            total += item_total

    bill_no += 1

    final_bill = {
        "bill_no": bill_no,
        "items": items,
        "grand_total": total
    }

    # Reset cart for next customer

    for fruit in fruit_count:
        fruit_count[fruit] = 0

    return final_bill
