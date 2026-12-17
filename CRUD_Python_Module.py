# CRUD_Python_Module

from pymongo import MongoClient 
from bson.objectid import ObjectId 

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username, password, host, port, database, collection): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aacuser. 
        # 
        # Connection Variables 
        # 
        USER = username
        PASS = password
        HOST = host
        PORT = port
        DB = database
        COL = collection
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER,PASS,HOST,PORT)) 
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 


   
    # Method to implement the C(reate) in CRUD.
    def create(self, data):
        if data is not None:
            try:
                self.collection.insert_one(data)
                return True
            except Exception as e:
                print("Create failed:", e)
                return False
        else:
            raise Exception("Nothing to save, because data parameter is empty")

    
    # Method to implement the R(ead) in CRUD.
    def read(self, data):
        if data is not None:
            try:
                result = self.collection.find(data)
                return list(result)
            except Exception as e:
                print("Read failed:", e)
                return []
        else:
            raise Exception("Nothing to read, because query parameter is empty")
               
       
    # Method to implement the U(pdate) in CRUD.
    def update(self, lookup, update_data):
        if lookup is not None and update_data is not None:
            try:
                result = self.collection.update_many(
                    lookup,
                    update_data
                )
                return result.modified_count
            except Exception as e:
                print("Update failed:", e)
                return 0
        else:
            raise Exception("Lookup or update data parameter is empty")
            
    # Method to implement the D(elete) in CRUD.
    def delete(self, lookup):
        if lookup is not None:
            try:
                result = self.collection.delete_many(lookup)
                return result.deleted_count
            except Exception as e:
                print("Delete failed:", e)
                return 0
        else:
            raise Exception("Nothing to delete, because lookup parameter is empty")       