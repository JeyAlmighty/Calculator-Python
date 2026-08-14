
#Tambah/Add
def add(x,y):
    
    return x + y

#Kurang/Substract
def substract(x,y):

    return x - y

#Perkalian/Multiply
def multiply(x,y):

    return x * y

#Pembagian/Divide
def divide(x,y):

    return x / y

#Modulus
def modulus(x,y):

    return x % y

print("Pilih operasi.")
print("1.Tambah")
print("2.Kurang")
print("3.Kali")
print("4.Bagi")
print("5.Modulus")
print("6. Keluar")

choice = input("Masukan angka (1,2,3,4,5,6) \n")

num1 = int(input("Masukan angka pertama: "))
num2 = int(input("Masukan angka kedua: "))

# Loop Operasi Hitungan
i = 1
while i < 6:
    
    if choice > '6':
     print("Hanya ada pilihan 1 - 6 \n")
     print("Kamu Keluar!")
     break
     
    elif choice == '6':          
        print("Kamu keluar!")  
        break
                     
    elif choice == '1':
        print(num1," + ",num2," = ", add(num1,num2))
        break

    elif choice == '2':
        print(num1," - ",num2," = ", substract(num1,num2))
        break

    elif choice == '3':
        print(num1," x ",num2," = ", multiply(num1,num2))    
        break

    elif choice == '4':
        print(num1," / ",num2," = ", divide(num1,num2))
        break

    elif choice == '5':
        print(num1," % ",num2," = ", modulus(num1,num2))
        break
    

   

