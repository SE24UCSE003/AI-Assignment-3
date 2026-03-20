from dijkstra import run_dijkstra
from static_ugv import run_static
from dynamic_ugv import run_dynamic

def main():
    while True:
        print("\n========= UGV PATH PLANNING =========")
        print("1. Dijkstra (India Cities)")
        print("2. Static UGV (A* with obstacles)")
        print("3. Dynamic UGV (Real-time obstacles)")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            run_dijkstra()
        elif choice == "2":
            run_static()
        elif choice == "3":
            run_dynamic()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

# VERY IMPORTANT LINE
if __name__ == "__main__":
    main()