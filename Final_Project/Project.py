import os

# |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||| #
#                       File Management class                              #
# |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||| #

class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def create_file(self):
        file = open(self.filename, 'a')
        file.close()
        print(f"File '{self.filename}' created Successfully.")
        print("File creation process completed.")

    def write_to_file(self, data_list):
        file = open(self.filename, 'a')
        for item in data_list:
            file.write(item)
            file.write("\n")
        file.close()
        print(f"Data written to '{self.filename}'.")
        print("Write operation completed.")

    def read_file(self):
        file = open(self.filename, 'r')
        content = file.read()
        print("File content:")
        print(content)
        file.close()
        print(f"File '{self.filename}' read successfully.")
        print("Read operation completed.")
    
    # Turning all of the item in file into dictionary
    def file_to_dict(self):
        file = open(self.filename, 'r')
        data_dict = {}
        index = 1
        while True:
            line = file.readline()
            if line == "":
                break
            line = line.strip() # removing the \n from the string
            if line != "":
                data_dict[index] = line
                index += 1
        file.close()
        return data_dict
    
    # Turning the dictionary that we get from file_to_dict back into the file
    # this helps us manipulate the data inside of the file
    def dict_to_file(self, data_dict):
        file = open(self.filename, 'w')
        for key in data_dict:
            file.write(data_dict[key])
            file.write("\n")
        file.close()

    def add_item(self, item):
        data_dict = self.file_to_dict()
        # this turn all key in dict to its own dict and using max to find the max ID inside of the dict and +1 it
        # if there is no item in the dict that is made the default value is 0
        new_id = max(data_dict.keys(), default=0) + 1
        data_dict[new_id] = item
        self.dict_to_file(data_dict)
        print(f"Item '{item}' Added Successfully.")

    def update_item(self, item_id, new_value):
        try:
            data_dict = self.file_to_dict()
            data_dict[item_id] = new_value
            print(f"Item '{data_dict[item_id]}' updated successfully to {new_value}")
            self.dict_to_file(data_dict)
        except KeyError:
            print("Error: ID not found.")

    def delete_item(self, item_id):
        try:
            data_dict = self.file_to_dict()
            deleted_item = data_dict[item_id]
            del data_dict[item_id]
            print(f"Item '{deleted_item}' deleted successfully.")
            self.dict_to_file(data_dict)
        except KeyError:
            print("Error: ID not found.")

# |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||| #
#                              Product Class                               #
# |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||| #
class Product:
    def __init__(self, id, name, price, stock):
        self.id = int(id)
        self.name = name
        self.price = float(price)
        self.stock = stock
    
    def display_info(self):
        print(f"{self.id}  {self.name}  {self.price}  {self.stock}")
    
    def update_stock(self, amount):
        self.stock -= amount
# |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||| #
#                                FUNCTIONS                                 #
# |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||| #

def display_menu():
    print("=========================================")
    print("        CLOTHING STORE POS SYSTEM")
    print("=========================================")
    print("1. View Products")
    print("2. View Cart")
    print("3. Checkout")
    print("4. Admin Login")
    print("5. Exit")


# |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||| #
#                          POS SYSTEM LOOP                                 #
# |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||| #
while True:
    pass



