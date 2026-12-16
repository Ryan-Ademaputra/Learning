# program cek unmur

user = int(input('Berapa Umur Kamu? '))

if user < 13:
    print("Anak - anak")
elif user < 18:
    print("Remaja")
else:
    print("Dewasa")