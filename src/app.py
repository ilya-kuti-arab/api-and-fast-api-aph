from fastapi import FastAPI

app = FastAPI()

@app.get ('/')
def home():
    return {"HELLO": "MY NAME ILYA"}

mylist = []

@app.post ("/items/<new_item>")
def add_item(new_item):
    mylist.append (new_item)
    return {"mylist": mylist}

@app.get("/getitems/")
def getitem():
    return {"all_items": mylist}

@app.get("/getitem/{ItemIndex}")
def get_item (itemindex):
    index = int (itemindex)
    if index < len (mylist):
        return {"item": mylist[index]}
    else:
        return {"error in index"}
    
@app.delete ("/deletItem/{itemindex}")
def deleteitem (itemindex):
    index = int (itemindex)
    if index < 0 or index > len (mylist):
        return {"Error in itemindex / check it agein"}
    else:
        mylist.pop (index)
        return {f"item in {index} delete sucessfuly"}
    
@app.put ("/update/{itemid}")
def update_item (itemid:int, newitem:int):
    if itemid <0 or itemid > len (mylist):
        return {"error in itemindex / check it agein"}
    else:
        mylist [itemid] = newitem
        return {f"item in {itemid} update to {newitem} succesfully"}

@app.get ("/lastitem/{itemindex}")
def last_item ():
    return {f"last item in list is: {mylist[-1]}"}

# @app.delete ("/removeitem/{itemremove}")
# def removitem (itemid):
#     index = int (itemid)
#     if index <0 or index > len (mylist):
#         return {"error"}
#     else:
#         mylist.remove (itemid)

@app.delete ("/deletedate/{item}")
def delete_by_item (item):
    if item in mylist:
        mylist.remove (item)
        return {f"{item} removed succesfully"}
    else:
        return {f"{item} dosent exit in mylist"}