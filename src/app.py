from fastapi_offline import FastAPIOffline

app = FastAPIOffline()

mylist = [100, 200, 300, 400]

@app.get('/') #root address  adres file bdon hich chiz ezafeii
def get_home():
    return {"HELLO" : "WORLD"}

@app.get("/home")
def get_index():
    return{"welcome" : "To my website Base AI Revelution"}

@app.get("/getall")
def get_all_items():
    return {"item" : mylist}

@app.post("/add-item/{new_item}")
def add_item(new_item:int):
    mylist.append(new_item)
    return {"item with new members" : mylist}

@app.post("/add-item-byindex/")
def add_item_by_index(index:int, new_item:int):
    if index < len(mylist):
        mylist.insert(index, new_item)
        return f"{new_item} inserted in index: {index}"
    else:
        return f"Index out of range"

@app.delete("/delete-item/{index}")
def delete_item_by_index(index: int):
    if index < len(mylist):
        temp = mylist.pop(index)
        return f"{temp} deleted from my list"
    else:
        return f"index {index} out of range"

@app.delete("/remove-item/{item}")
def remove_by_item(item:int):
    if item in mylist:
        mylist.remove(item)
        return f"{mylist} List Updated "
    else:
        return f"{item} not exists"

@app.put("/update-by-index/")
def update_by_index(index: int, new_item: int):
    if index < len(mylist):
        mylist[index] = new_item
        return f"my list after update : {mylist}"
    else:
        return f"index {index} out of range"

@app.put("/update-by-item/")
def update_by_item(old_item: int, new_item: int):
    if old_item in mylist:
        temp = mylist.index(old_item)
        mylist[temp] = new_item
        return f"my list after update : {mylist}"
    else:
        return f"{old_item} not exists."


