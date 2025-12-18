import os

# Base directory
BASE_DIR = r"d:\9StudyMitra\data\raw\pyqs"

# List of states
STATES = [
    "Andhra_Pradesh", "Telangana", "Tamil_Nadu", "Kerala", "Karnataka",
    "Maharashtra", "Gujarat", "Rajasthan", "Uttar_Pradesh", "Bihar",
    "Jharkhand", "West_Bengal", "Odisha", "Punjab", "Haryana",
    "Himachal_Pradesh", "Uttarakhand", "Chhattisgarh", "Madhya_Pradesh",
    "Assam", "Tripura", "Manipur", "Meghalaya", "Mizoram", "Nagaland",
    "Arunachal_Pradesh", "Goa", "Jammu_Kashmir", "Ladakh", "Delhi"
]

def create_folders():
    if not os.path.exists(BASE_DIR):
        print(f"Base dir {BASE_DIR} does not exist!")
        return

    count = 0
    for state in STATES:
        # Check existing pattern preference or default
        # We will create both 10 and 12
        for cls in ["10", "12"]:
            # Pattern: State_Board_Class (Most common in exam names)
            folder_name = f"{state}_Board_{cls}"
            
            # Special case matching for existing folders if any
            if state == "Maharashtra":
                # Existing is Maharashtra_12
                folder_name = f"{state}_{cls}"
            elif state == "Tamil_Nadu":
                # Existing is TN_Board_12, but we have Tamil_Nadu in list.
                # Let's standardize on Tamil_Nadu_Board for clarity or keep TN?
                # The user list had "Tamil Nadu". I'll use full name to be safe.
                pass 

            path = os.path.join(BASE_DIR, folder_name)
            if not os.path.exists(path):
                os.makedirs(path)
                print(f"Created: {folder_name}")
                count += 1
            else:
                print(f"Exists: {folder_name}")

    print(f"\nTotal new folders created: {count}")

if __name__ == "__main__":
    create_folders()
