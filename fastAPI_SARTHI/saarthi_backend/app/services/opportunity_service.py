OPPORTUNITIES = [
 {"id":"mushroom","name":"Mushroom Farming","match":"Strong Match","investment":"₹40,000 – ₹80,000","demand":"Promising","risk":"Moderate","description":"A compact agriculture-based business that can work well with controlled space and local market access.","reasons":["Fits your available budget","Can use existing land/resources","Potential demand from nearby markets"],"requirements":["Growing room or shaded space","Spawn and substrate","Basic hygiene setup"],"challenges":["Temperature and humidity control","Short shelf life","Need for market linkage"]},
 {"id":"printing","name":"Digital Printing & Documentation","match":"Good Match","investment":"₹70,000 – ₹1,40,000","demand":"Growing","risk":"Low to Moderate","description":"A service business for printing, scanning, online forms, document assistance and basic digital services.","reasons":["Limited nearby services","Useful for students and residents","Recurring day-to-day demand"],"requirements":["Computer","Printer/scanner","Reliable internet"],"challenges":["Power/internet dependency","Equipment maintenance","Location visibility"]},
 {"id":"rental","name":"Farm Equipment Rental","match":"Worth Exploring","investment":"₹1,00,000+","demand":"Seasonal but useful","risk":"Moderate","description":"Rent commonly-needed agricultural tools to nearby farmers who may not want to buy equipment.","reasons":["Useful in farming clusters","Can reduce purchase burden for farmers","Potential repeat customers"],"requirements":["Equipment","Storage","Transport support"],"challenges":["Maintenance","Seasonal demand","Damage management"]}
]

def list_opportunities(category=None):
    if not category or category.lower() == "all": return OPPORTUNITIES
    c=category.lower()
    if c == "agriculture": return [x for x in OPPORTUNITIES if x["id"] in {"mushroom","rental"}]
    if c == "services": return [x for x in OPPORTUNITIES if x["id"] == "printing"]
    if c == "low investment": return [x for x in OPPORTUNITIES if x["id"] == "mushroom"]
    return []

def get_opportunity(opportunity_id):
    return next((x for x in OPPORTUNITIES if x["id"] == opportunity_id), None)
