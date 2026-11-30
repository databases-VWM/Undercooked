import mysql.connector
from ingredient import *

# Allows for dynamic creation of an object from the database
class Recipe:
    def __init__(self, recipe_name: str, connection):
        self.connection = connection
        cursor = self.connection.cursor()
        
        try:
            cursor.execute(
                "SELECT * FROM recipes WHERE recipe_name = %s",
                (recipe_name, )
            )
            self.name = recipe_name
            recipe_tuple = cursor.fetchone()
            self.required_cookbook = recipe_tuple[1]
            self.price = recipe_tuple[2]
            # string lists contain [ingredient id, quantity(str)]
            self.raw_ingredients: list[list[str]] = []
            
            cursor.execute(
                "SELECT * FROM recipe_ingredients WHERE recipe_name = %s",
                (recipe_name, )
            )
            ingredients_tuples_list = cursor.fetchall()
            
            for ingredients_tuple in ingredients_tuples_list:
                ingredient_list: list[str] = []
                ingredient_list.append(ingredients_tuple[1])
                ingredient_list.append(ingredients_tuple[2])
                self.raw_ingredients.append(ingredient_list)
            
        finally:
            cursor.close()
        # fileObject = open("../assets/JSON/recipes.json", "r")
        # fileData = json.load(fileObject)[recipe_name]

        # # Imported Properties
        # self.name = fileData["name"]
        # self.raw_ingredients: list[list[str]] = fileData["Ingredients"]
        # self.required_cookbook: str = fileData["Cookbook"]
        # self.workstation: str = fileData["Workstation"]
        
    def display_ingredients(self) -> str:
        ingredients_str = ""
        for i in range(len(self.raw_ingredients)):
            ingredient_name: str = get_ingredient_name_from_id(self.connection, self.raw_ingredients[i][0])
            ingredients_str += str(ingredient_name) + ": " + str(self.raw_ingredients[i][1])
            if i != len(self.raw_ingredients) - 1:
                ingredients_str += "\n\t"
        return ingredients_str

# Retrieves all recipe names
def get_recipe_names(connection) -> list[str]:
    cursor = connection.cursor()
    recipes_list: list[str] = []
    try:
        cursor.execute(
            "SELECT recipe_name FROM recipes"
        )
        result = cursor.fetchall()
        for res_tuple in result:
            recipes_list.append(res_tuple[0])
        return recipes_list
    finally:
        cursor.close()