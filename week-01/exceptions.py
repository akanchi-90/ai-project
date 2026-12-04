def main():
    x = input("Fraction ")
    while True :
        try:
            num,den = x.split("/")
            z = round(int(num)/int(den) * 100)
            if z > 100 :
                raise ValueError
            elif  99 <= z <= 100 : 
                print("F")
            elif  0 <= z <= 1 : 
                print("E")
            else :
                print(f"{z}%")
            return
        except (ValueError, ZeroDivisionError) :
            pass


main()