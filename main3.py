def open_doll(doll):
    if isinstance(doll, str):
        print(f"Found the tiny toy: {doll}!")
        return
    print("Opening the doll...")
    open_doll(doll[0])

my_doll = [[[[[[[[[["Tiny Bear"]]]]]]]]]]
open_doll(my_doll)