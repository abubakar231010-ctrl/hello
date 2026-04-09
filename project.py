class HomeSystem:
    def __init__(self, family_name, wifi_pass, gate_pass):
        # Public data
        self.family_name = family_name
        
        # Pdta
        self.__system_password = "12356" 
        self.__wifi_password = wifi_pass
        self.__gate_password = gate_pass

    # --- P M ---
    def update_family_name(self, new_name):
        self.family_name = new_name
        print(f"✔️ Success: Family name updated to '{self.family_name}'.")

    def update_system_pass(self, new_pass):
        self.__system_password = new_pass
        print("✔️ Success: System Admin password changed.")

    def update_wifi(self, new_wifi):
        self.__wifi_password = new_wifi
        print(f"✔️ Success: WiFi password changed to '{self.__wifi_password}'.")

    def update_gate(self, new_gate):
        self.__gate_password = new_gate
        print(f"✔️ Success: Front gate password changed to '{self.__gate_password}'.")

    def view_status(self):
        print(f"\n--- [SYSTEM STATUS] ---")
        print(f"Family: {self.family_name}")
        print(f"WiFi Pass: {self.__wifi_password}")
        print(f"Gate Pass: {self.__gate_password}")


#
my_home = HomeSystem("Saad", "HW2026", "9988")

# 
print("--- Welcome to the Smart Home Security System ---")
print("Are you the: \n1. Parent \n2. Child")
role = input("Enter choice (1 or 2): ")

#
if role == '1':
    parent_pass = input("Enter Parent Password: ")
    
    if parent_pass == "12356":
        print(f"\nAccess Granted. Welcome back, Parent of the {my_home.family_name} household.")
        print("What would you like to change?")
        print("1. Family Name\n2. System Password\n3. WiFi Password\n4. Front Gate Password\n5. View All Settings")
        
        choice = input("Select option (1-5): ")
        
        if choice == '1':
            my_home.update_family_name(input("Enter new Family Name: "))
        elif choice == '2':
            my_home.update_system_pass(input("Enter new System Password: "))
        elif choice == '3':
            my_home.update_wifi(input("Enter new WiFi Password: "))
        elif choice == '4':
            my_home.update_gate(input("Enter new Front Gate Password: "))
        elif choice == '5':
            my_home.view_status()
        else:
            print("Invalid selection.")
    else:
        print("❌ ACCESS DENIED: Incorrect Parent Password.")

# --- C L ---
elif role == '2':
    print("\n--- CHILD ACCESS GRANTED ---")
    print("System Message: 'Why are you in family system!!'")
    print("--------------------------------")
    print("1. EMERGENCY")
    print("2. REQUEST SERVICE (Food/Help)")
    
    child_choice = input("Select an option (1 or 2): ")

    if child_choice == '1':
        print("\n🚨 !!! EMERGENCY MODE ACTIVATED !!! 🚨")
        print("A. Call Police\nB. Call Fire Dept\nC. Medical Emergency")
        # Using .upper() so 'a' or 'A' both work!
        type_of_emergency = input("Select type (A/B/C): ").upper()
        print(f"\n[ALERT] Dispatching help to the {my_home.family_name} residence.")
        print("Stay calm. The Parent has been notified.")

    elif child_choice == '2':
        print("\n--- SERVICE REQUEST ---")
        request = input("What do you need? (e.g., Pizza, Uber, Plumber): ")
        print(f"Request for '{request}' sent to Parent for approval.")
    else:
        print("Invalid selection. System logging out.")

else:
    print("Invalid role selection. Please restart.")