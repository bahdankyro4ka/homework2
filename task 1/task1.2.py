from datetime import datetime

# Pricing dictionary (approximate AWS-style pricing)
HOURLY_RATES = {
    ("micro",  "Linux"):   0.010,
    ("micro",  "Windows"): 0.015,
    ("small",  "Linux"):   0.020,
    ("small",  "Windows"): 0.030,
    ("medium", "Linux"):   0.040,
    ("medium", "Windows"): 0.060,
    ("large",  "Linux"):   0.080,
    ("large",  "Windows"): 0.120,
}

instances = []   # List of instance dictionaries


# ------------------------------------------------------------
# Utility Functions
# ------------------------------------------------------------

def get_elapsed_hours(start_time):
    return (datetime.now() - start_time).total_seconds() / 3600


def calculate_cost(instance):
    rate = HOURLY_RATES[(instance["type"], instance["os"])]
    if instance["status"] == "running":
        hours = get_elapsed_hours(instance["start_time"])
    else:
        hours = instance["total_hours"]
    return rate * hours


def find_instance(name):
    for inst in instances:
        if inst["name"] == name:
            return inst
    return None


# ------------------------------------------------------------
# Menu Operations
# ------------------------------------------------------------

def provision_instance():
    name = input("Enter instance name: ").strip()

    if find_instance(name):
        print("Error: An instance with that name already exists.\n")
        return

    while True:
        inst_type = input("Choose type (micro/small/medium/large): ").strip().lower()
        if inst_type in ["micro", "small", "medium", "large"]:
            break
        print("Invalid type. Try again.")

    while True:
        os = input("Choose OS (Linux/Windows): ").strip().capitalize()
        if os in ["Linux", "Windows"]:
            break
        print("Invalid OS. Try again.")

    instance = {
        "name": name,
        "type": inst_type,
        "os": os,
        "start_time": datetime.now(),
        "status": "running",
        "total_hours": 0
    }

    instances.append(instance)
    print(f"Instance '{name}' provisioned successfully.\n")


def list_instances():
    running_instances = [i for i in instances if i["status"] == "running"]

    if not running_instances:
        print("No running instances.\n")
        return

    print("\nRunning instances:")
    print(f"{'Name':<12}{'Type':<8}{'OS':<10}{'Running (hrs)':<15}{'Cost so far':<12}")

    total = 0

    for inst in running_instances:
        hours = get_elapsed_hours(inst["start_time"])
        cost = calculate_cost(inst)
        total += cost
        print(f"{inst['name']:<12}{inst['type']:<8}{inst['os']:<10}"
              f"{hours:<15.2f}${cost:<.4f}")

    print(f"\nTotal current bill (running only): ${total:.4f}\n")


def terminate_instance():
    name = input("Enter instance name to terminate: ").strip()
    inst = find_instance(name)

    if not inst:
        print("Instance not found.\n")
        return

    if inst["status"] != "running":
        print("Instance is already terminated.\n")
        return

    hours = get_elapsed_hours(inst["start_time"])
    inst["total_hours"] = hours
    inst["status"] = "terminated"

    final_cost = calculate_cost(inst)

    print(f"Instance '{name}' terminated.")
    print(f"Final running time: {hours:.2f} hours")
    print(f"Final cost: ${final_cost:.4f}\n")


def show_total_bill():
    total = 0
    for inst in instances:
        total += calculate_cost(inst)

    print(f"\nTotal bill (all instances): ${total:.4f}\n")


# ------------------------------------------------------------
# Main Menu Loop
# ------------------------------------------------------------

def main():
    while True:
        print("IaaS Management Console")
        print("1. Provision Instance")
        print("2. List Running Instances")
        print("3. Terminate Instance")
        print("4. Show Total Bill")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        print()

        if choice == "1":
            provision_instance()
        elif choice == "2":
            list_instances()
        elif choice == "3":
            terminate_instance()
        elif choice == "4":
            show_total_bill()
        elif choice == "5":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()