# Class List Manager - Group 12
# MIS 211 Bonus Assignment (GitHub Teamwork)

names = ["Sara", "Noura", "Lama", "Reem", "Amal", "Lama"]


# ===== Each student adds her function BELOW this line =====

# Written by: Reem (task 1)
def count_names(names):
    return len(names)

# Written by: Norah (task 2)
def search_name(names, name):
    return name in names 

# ===== Each student adds her function ABOVE this line =====


def main():
    print("Welcome to the Class List Manager!")
    print("Class list:", names)
    print("Number of names:", count_names(names))
    print("Search 'Lama':", search_name(names, "Lama"))
    print("Search 'Nawal':", search_name(names, "Nawal"))


main()
