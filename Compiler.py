import os
import textwrap
import json 
import csv
print("\x1b[2J\033[H")

def interface():
    screen_template = """
    .......................................
    .                                     .
    .        XP-Navigation-Complier       .
    .                                     .
    .......................................
    """ 

    print(textwrap.dedent(screen_template))
    input("\n>> Press any keys to continue...")

    def linking_handling(): 
        print("\x1b[2J\033[H")
        REFERENCE_FILES_PATH = "Reference\simulation-root-directory-path.json"

        with open(REFERENCE_FILES_PATH, "r") as file:
            reference = json.load(file)

        if reference["is_inserted"] == False:

            dialogue = f"""
            > Providing a root directory reference...
            
            Instruction: Check the path below to determine if the path is correct in referencing to the simulation's root directory...
        
            * If yes, proceed to continue by typing "Y".
            * If not, type any character to decline and provide a reference, expressed in absoluet path, to the root directory. 
        

            [Current Path]: '{reference["root_directory"]}' 
            __________________________________________
            """

            print(textwrap.dedent(dialogue))

            confirmation = input("\n>>> Is this the correct reference? [Y/Char]:")

            if confirmation == "Y":
                reference["is_inserted"] = True
                with open(REFERENCE_FILES_PATH, "w") as file:
                    json.dump(reference, file, indent=4)

                return reference["root_directory"]
            else: 
                while True: 
                    reference_entry = input("\n>>> Enter a path to the simulation's root directory [enter '!' to quit otherwise]: ")

                    if reference_entry == "!": 
                        return None
                    else: 
                        if os.path.exists(reference_entry) != True:
                            print(f"\n--> '{reference_entry}': the entry can't be found... <--")
                            continue
                        else:
                            reference["root_directory"] = reference_entry
                            reference["is_inserted"] = True

                            with open(REFERENCE_FILES_PATH, "w") as file:
                                json.dump(reference, file, indent=4)

                            entry_validation_outcome = f"""
                            '{reference_entry}': The entry is successfully detected and the reference configuration has been updated! 
                            
                            .........................................................
                            Files to access during the execution, based on the entry: 

                            # earth_fix.dat → {reference_entry}\Resources\default data\earth_fix.dat
                            # earth_nav.dat → {reference_entry}\Resources\default data\earth_nav.dat
                            # apt.dat → {reference_entry}\Resources\default scenery\default apt dat\Earth nav data\apt.dat
                            """

                            print(textwrap.dedent(entry_validation_outcome))

                            input("\n>> Press any keys to continue...")
                            return reference_entry
        else:
            return reference["root_directory"]
        
    def compiling(root_directory_entry):
        ROOT_DIRECTORY_REFERENCE = root_directory_entry

        if ROOT_DIRECTORY_REFERENCE is not None:
                with open("Reference\\airports.csv", "r",  encoding="utf-8") as file:
                    content = csv.reader(file)
                    
                    print("\n-- A list of airports belonging to the Greater Seattle Area --\n")

                    for x in content: 
                        if x[2] == "large_airport" or x[2] == "medium_airport" or x[2] == "small_airport": 
                            if (float(x[4]) > 17.70 and float(x[4]) < 18.55) and (float(x[5]) > -78.40 and float(x[5]) < -76.15):
                                print(f"#{x[2]}: {x[1]}") 
        else:
            pass 


    compiling(linking_handling())

interface()



