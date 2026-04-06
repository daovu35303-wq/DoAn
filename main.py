from src.convert import binary_to_image
from src.train_cnn import train
from src.monitor import monitor

def menu():
    print("""
1. Train CNN
2. Monitor realtime
3. Exit
""")

    choice = input("Chọn: ")

    if choice == "1":
        train()
    elif choice == "2":
        monitor()
    else:
        exit()

while True:
    menu()