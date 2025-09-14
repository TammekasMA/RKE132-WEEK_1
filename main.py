greeting ="Hello, world!"
print(greeting)

#kirjuta programm, mis küsib kasutajalt tema nime ja tervitab teda nimepidi.
#algus
#küsi kasutajalt tema first_name nime
#salvesta väärtus muutujasse first_name
#väljastab "Tere, <first_name>" 
#lõpp

first_name = input("Enter your first name:? ")
print("Tere, " + first_name + "!"  )
#f-string
print(f"Tere, {first_name}!" )

#küsib kasutajalt mitte ainult eesnime, vaid ka perekonnanime ning tervitaks tedanime ja perkonna nime järgi
first_name = input("Enter your first name:? ")
last_name = input("Enter your last name:? ")
print(f"Tere, {first_name} {last_name}!" )  
#lõpp
